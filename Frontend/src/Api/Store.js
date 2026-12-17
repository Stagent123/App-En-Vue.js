import { defineStore } from "pinia";
import { api } from "@/servicios/api"

export const useUsuarioStore = defineStore('Users',{
    state:() => {
        return {
            user: {
                id: null,
                nombre: '',
                rol: 'ninguno',
                foto: null,
                prestamos: false,
                is_superuser: false
            },
            autenticado: true,
            cargando: false,
            mostrarlogin: true,
            Carrito:false
        }
    },
    getters: {
        role: (state) => state.user?.rol || null,
        isAdmin: (state) => state.user?.is_superuser || false,
    },
    actions: {
      cambiar(){
        this.mostrarlogin = !this.mostrarlogin
        },
        CrearCarrito(){
          this.Carrito = !this.Carrito
        },
      async fetchUser() {
        this.cargando = true
        try {
          const response = await api.get('/Usuarios/Auth')
          this.user = response.data
          this.autenticado = true
        } catch (error) {
          this.user = null
          this.autenticado = false
        } finally {
          this.cargando = false
        }
      },
      async logout() {
        try {
          await api.post('Usuarios/Logout/')
        } finally {
          this.user = null
          this.autenticado = false
      }
    }
  }

})
export default useUsuarioStore;