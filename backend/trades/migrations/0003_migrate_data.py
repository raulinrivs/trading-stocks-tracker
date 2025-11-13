# Generated migration for data migration

from django.db import migrations


def migrate_users_and_transactions(apps, schema_editor):
    """
    Migra usuários de auth_user para accounts_user e vincula transações existentes
    """
    from django.contrib.auth.hashers import make_password
    
    db_alias = schema_editor.connection.alias
    
    with schema_editor.connection.cursor() as cursor:
        # 1. Verificar se existe usuário antigo
        cursor.execute("SELECT id, username, email, password, is_superuser, is_staff, is_active FROM auth_user LIMIT 1")
        old_user = cursor.fetchone()
        
        if old_user:
            user_id, username, email, password, is_superuser, is_staff, is_active = old_user
            
            # 2. Criar novo usuário em accounts_user com mesmo ID
            cursor.execute("""
                INSERT INTO accounts_user 
                (id, password, last_login, is_superuser, username, first_name, last_name, 
                 email, is_staff, is_active, date_joined, balance)
                SELECT id, password, last_login, is_superuser, username, first_name, last_name,
                       email, is_staff, is_active, date_joined, 0
                FROM auth_user
                ON CONFLICT (id) DO NOTHING
            """)
            
            print(f"Usuários migrados de auth_user para accounts_user")
        else:
            # 3. Se não existe usuário, criar um padrão
            cursor.execute("""
                INSERT INTO accounts_user 
                (username, password, email, is_superuser, is_staff, is_active, 
                 date_joined, first_name, last_name, balance)
                VALUES 
                ('admin', %s, 'admin@example.com', true, true, true, NOW(), '', '', 100000.00)
                RETURNING id
            """, [make_password('admin123')])
            
            user_id = cursor.fetchone()[0]
            print(f"Usuário admin criado com ID {user_id}")
        
        # 4. Vincular transações existentes ao usuário
        cursor.execute("""
            UPDATE trades_transaction 
            SET user_id = %s 
            WHERE user_id IS NULL
        """, [user_id if old_user else 1])
        
        cursor.execute("SELECT COUNT(*) FROM trades_transaction WHERE user_id = %s", [user_id if old_user else 1])
        count = cursor.fetchone()[0]
        print(f"{count} transações vinculadas ao usuário ID {user_id if old_user else 1}")


class Migration(migrations.Migration):

    dependencies = [
        ('trades', '0002_transaction_user'),
        ('accounts', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(migrate_users_and_transactions, reverse_code=migrations.RunPython.noop),
    ]
