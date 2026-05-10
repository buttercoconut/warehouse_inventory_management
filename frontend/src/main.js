import { createApp } from 'vue';
import App from './App.vue';
import axios from 'axios';

const app = createApp(App);

// Set axios base URL
axios.defaults.baseURL = 'http://localhost:8000';

app.mount('#app');
