# Tailwind CSS + PrimeVue - Guia de Uso

## Configuração Implementada

Para evitar conflitos entre Tailwind CSS e PrimeVue, foram aplicadas as seguintes estratégias:

### 1. Prefixo 'tw-' nas classes Tailwind
Todas as classes Tailwind agora usam o prefixo `tw-`. Exemplos:
```html
<!-- Antes (não usar) -->
<div class="flex gap-4 p-4">

<!-- Agora (correto) -->
<div class="tw-flex tw-gap-4 tw-p-4">
```

### 2. Preflight desabilitado
O reset CSS do Tailwind foi desabilitado para não interferir nos estilos do PrimeVue.

### 3. Ordem de importação com camadas CSS
O arquivo `tailwind.css` usa `@layer` para controlar a especificidade:
- `tailwind-base`: estilos base do Tailwind
- `primevue`: camada reservada para PrimeVue (maior especificidade)
- `tailwind-components`: componentes do Tailwind
- `tailwind-utilities`: utilitários do Tailwind

### 4. Ordem de importação no main.ts
```typescript
import './assets/tailwind.css'  // Tailwind primeiro
import 'primeicons/primeicons.css'  // PrimeIcons depois
```

## Exemplos de Uso

### Layout com Tailwind
```vue
<template>
  <div class="tw-container tw-mx-auto tw-p-4">
    <div class="tw-grid tw-grid-cols-3 tw-gap-4">
      <!-- Componentes PrimeVue mantêm seus estilos -->
      <Card>
        <template #content>
          <p class="tw-text-lg tw-font-bold">Conteúdo</p>
        </template>
      </Card>
    </div>
  </div>
</template>
```

### Combinando Tailwind + PrimeVue
```vue
<template>
  <!-- Container Tailwind -->
  <div class="tw-flex tw-flex-col tw-gap-6 tw-p-6">
    <!-- Componente PrimeVue com classes Tailwind para spacing -->
    <Card class="tw-shadow-lg">
      <template #content>
        <div class="tw-flex tw-items-center tw-justify-between">
          <h2 class="tw-text-2xl tw-font-semibold">Título</h2>
          <Button label="Ação" icon="pi pi-check" />
        </div>
      </template>
    </Card>
  </div>
</template>
```

## Classes Tailwind mais úteis (lembre do prefixo tw-)

### Layout
- `tw-flex`, `tw-grid`, `tw-block`, `tw-inline`
- `tw-container`, `tw-mx-auto`
- `tw-gap-{size}`, `tw-space-{x|y}-{size}`

### Sizing
- `tw-w-{size}`, `tw-h-{size}`
- `tw-max-w-{size}`, `tw-min-h-{size}`

### Spacing
- `tw-p-{size}`, `tw-m-{size}`
- `tw-px-{size}`, `tw-py-{size}`, `tw-mt-{size}`, etc.

### Typography
- `tw-text-{size}`, `tw-font-{weight}`
- `tw-text-{color}`, `tw-text-center`

### Colors
- `tw-bg-{color}`, `tw-text-{color}`, `tw-border-{color}`

### Responsive
- `md:tw-flex`, `lg:tw-grid-cols-3`, etc.

## ⚠️ Importante

1. **SEMPRE use o prefixo `tw-`** nas classes Tailwind
2. **NÃO modifique** classes de componentes PrimeVue
3. **Prefira Tailwind para**: layout, spacing, sizing, responsive
4. **Prefira PrimeVue para**: componentes interativos (Button, DataTable, Dialog, etc.)
