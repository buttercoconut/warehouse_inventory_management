<template>
  <div>
    <h2>Inventory List</h2>
    <table>
      <thead>
        <tr>
          <th>Product ID</th>
          <th>Name</th>
          <th>Location</th>
          <th>Quantity</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in inventory" :key="item.id">
          <td>{{ item.product_id }}</td>
          <td>{{ item.product_name }}</td>
          <td>{{ item.location_name }}</td>
          <td>{{ item.quantity }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import axios from 'axios';

const inventory = ref([]);

const fetchInventory = async () => {
  try {
    const response = await axios.get('http://localhost:8000/api/inventory/');
    inventory.value = response.data;
  } catch (err) {
    console.error(err);
  }
};

onMounted(fetchInventory);
</script>

<style scoped>
  table {
    width: 100%;
    border-collapse: collapse;
  }
  th, td {
    border: 1px solid #ddd;
    padding: 8px;
  }
  th {
    background-color: #f2f2f2;
  }
</style>
