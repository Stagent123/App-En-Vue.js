<template>
    <div v-if="datos.length >=1" >
        <table>
            <thead>
                <th>
                    <td>
                        <label> Id de Libro </label>
                    </td>
                    <td>
                        <label> Id Invetario </label>
                    </td> 
                    <td> 
                        <label> Valor </label>
                    </td>
                    <td>
                        <label> Cantidad </label>
                    </td>
                    <td>
                        <label> Disponible a la Venta</label>
                    </td>
                    <td>
                        <label> Disponible para Prestamo</label>
                    </td>
                    <td>
                        <label> Modificar </label>
                    </td>
                    <td>
                        <label> Borrar </label>
                    </td>
                </th>
            </thead>
            <tbody>
                <tr v-for="inventario in form">
                    <td>
                        {{ inventario.id }}
                    </td>
                    <td>
                        {{ inventario.idivnetario }}
                    </td> 
                    <td> 
                        {{ inventario.valor }}
                    </td>
                    <td>
                        {{ inventario.cantidad }}
                    </td>
                    <td>
                        {{ inventario.disponibleVenta }}
                    </td>
                    <td>
                        {{ inventario.disponiblePrestamo }}
                    </td>
                    <td>
                        <router-link :to="{ name:'ModificarPrestamo', params: {id: inventario.id}}" > Modificar Inventario</router-link>
                    </td>
                    <td>
                        <button @click="BorrarInventario(inventario.id,inventario.libro)" > </button>
                    </td>
                </tr>
            </tbody>
        </table>            
    </div>
    <div v-else>
        <h1> No hay Inventario</h1>
    </div>



</template>

<script>
    import { api } from '@/servicios/api';
    export default {
        data() {
            return {
                form: []
            }
        },
        async mounted(){
            this.obtenerdatos()
        },
        methods: {
            async obtenerdatos(){
                try {
                    const response = await api.get('/Biblioteca/Inventario')
                    console.log('datos obtenidos correctamente') 
                } catch (error){
                    console.log('error',error)
                }
            },
            async BorrarInventario(id,libro){
                try {
                    const Libro = api.get(`/Biblioteca/Libros/${libro}`)
                    console.log('Libro encontrado',Libro)
                } catch(error) {
                    console.log ('No existe este Libro, Abortando')
                    return
                }
                const respuesta = confirm(`Usted quiere borrar el inventario "${id}"? del Libro: `, Libro.data.titulo)
                if ( respuesta === true){
                    try{
                        api.delete(`/Biblioteca/Prestamos/${id}`)
                        console.log("Inventario Borrado")
                        this.BuscarDatos()
                    } catch(error){
                        console.log('Ocurrio un error', error)
                    }

                }
            }  
        }
    }
    

</script>