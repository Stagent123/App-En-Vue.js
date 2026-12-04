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
                </th>
            </thead>
            <tbody>
                <tr>
                    <td>
                        {{ this.form.id }}
                    </td>
                    <td>
                        {{ this.form.idivnetario }}
                    </td> 
                    <td> 
                        {{ this.form.valor }}
                    </td>
                    <td>
                        {{ this.form.cantidad }}
                    </td>
                    <td>
                        {{ this.form.disponibleVenta }}
                    </td>
                    <td>
                        {{ this.form.disponiblePrestamo }}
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
            }
        }
    }
    

</script>