<script setup>
import { ref, onMounted } from 'vue'
import { api } from "@/servicios/api"


const events = ref([])
const loading = ref(true)

const fetchGitHubEvents = async () => {
  try {
    const response = await api.get('/Github')
    console.log(response)
    events.value = response.data
  } catch (error) {
    console.error("Error al cargar eventos de GitHub:", error)
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchGitHubEvents()
})
</script>

<template>
  <div class="p-6">
    <h2 class="text-xl font-bold mb-4">Historial de Webhooks de G itHub</h2>
    <ul class="space-y-3">
      <div v-if="Array.isArray(events) && events.length > 0">
        <li v-for="(event, index) in events.filter(Boolean)" :key="event.id ?? index">
        <span>{{ (event.type ?? '').toUpperCase() }}</span>
        Repositorio: <strong>{{ event.repository }}</strong> 
        por <span class="italic">{{ event.sender }}</span> 
        <span class="text-gray-500 text-sm float-right">{{ new Date(event.created_at).toLocaleString() }}</span>
      </li>
      </div>
      <div v-else>
        <p> No hay Eventos Prueba 9</p>
      </div>
    </ul>

      <button type="button" @click="fetchGitHubEvents" class="btn btn-primary"> Recargar</button>
    </div>

</template>