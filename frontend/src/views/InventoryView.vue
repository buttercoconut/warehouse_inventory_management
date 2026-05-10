<template>
  <div>
    <h1>Warehouse Inventory Management</h1>
    <InventoryList />
    <InventoryForm />
  </div>
</template>

<script setup>
import InventoryList from '@/components/InventoryList.vue';
import InventoryForm from '@/components/InventoryForm.vue';
</script>

<style scoped>
  h1 {
    text-align: center;
    margin-bottom: 20px;
  }
</style>
