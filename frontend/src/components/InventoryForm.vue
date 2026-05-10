<template>
  <div>
    <h2>Inventory Form</h2>
    <form @submit.prevent="submitForm">
      <div>
        <label for="product_id">Product ID:</label>
        <input id="product_id" v-model="form.product_id" required />
      </div>
      <div>
        <label for="location_id">Location ID:</label>
        <input id="location_id" v-model="form.location_id" required />
      </div>
      <div>
        <label for="quantity">Quantity:</label>
        <input id="quantity" type="number" v-model.number="form.quantity" required />
      </div>
      <button type="submit">Add Inventory</button>
    </form>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import axios from 'axios';

const form = ref({
  product_id: '',
  location_id: '',
  quantity: 0,
});

const submitForm = async () => {
  try {
    await axios.post('http://localhost:8000/api/inventory/', form.value);
    alert('Inventory added successfully');
    form.value = { product_id: '', location_id: '', quantity: 0 };
  } catch (err) {
    console.error(err);
    alert('Error adding inventory');
  }
};
</script>

<style scoped>
  form {
    display: flex;
    flex-direction: column;
    max-width: 400px;
  }
  div {
    margin-bottom: 10px;
  }
  label {
    margin-bottom: 5px;
  }
  input {
    padding: 5px;
    font-size: 1rem;
  }
  button {
    padding: 8px 12px;
    font-size: 1rem;
    cursor: pointer;
  }
</style>
