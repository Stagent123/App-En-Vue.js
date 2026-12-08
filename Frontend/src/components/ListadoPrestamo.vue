<style>

</style>

<template>
    <div>
        <h1>

        </h1>
    </div>
    <table v-if="datos.length>=1">
        <thead> 
            <th>
                <td> Id Libro </td>
                <td> Id Prestamo </td>
                <td> Id Usuario</td>
                <td> Fecha Inicial </td>
                <td> Fecha Regresado </td>
                <td> Fecha Limite </td>
                <td> Se Regreso? </td>
                <td> Comentario </td>
                <td> Estado Prestamo </td>
                <td> Estado Devolucion </td>
                <td> Modificar </td>
                <td> Borrar </td>
            </th>
            
        </thead>
        <tbody>
            <tr v-for="Prestamo in Prestamos">
                <td> {{ Prestamo.idlibro }}</td>
                <td> {{ Prestamo.IdPrestamo }}</td>
                <td> {{ Prestamo.idUsuario }}</td>
                <td> {{ Prestamo.FechaInicial }}</td>
                <td> {{ Prestamo.FechaRegresado }}</td>
                <td> {{ Prestamo.FechaLimite }}</td>
                <td> {{ Prestamo.Seregreso }}</td>
                <td> {{ Prestamo.Comentarios }}</td>
                <td> {{ Prestamo.EstadoPrestamo }}</td>
                <td> {{ Prestamo.EstadoDevolucion }}</td>
                <td> <router-link :to="{ name: 'ModificarPrestamo', params: {id: Prestamo.IdPrestamo}}"> Modificar Prestamo </router-link> </td>
                <td> <button @click="BorrarPrestamo( Prestamo.IdPrestamo , Prestamo.idUsuario)" type="button" class="btn btn-primary"> Eliminar</button> </td>
            </tr>
        </tbody>
    </table>
<p v-else> No Existen Prestamos a su nombre </p>
</template>

<script >
import { api } from '@/servicios/api';
export default {
    name: 'ListadoPrestamo',
    data(){
        return {
            Prestamos: []
        }
    },
    mounted(){
        this.BuscarDatos()
    },
    methods: {
        async BuscarDatos(){
            try{
                const response = api.get(`/Biblioteca/Prestamos/`)
                if (response.data.length >= 1){
                    this.datos = response.data
                    console.log('Datos de Prestamos conseguidos')
                }
            }catch(error){
                console.log('Error',error)
            }
        },
        async BorrarPrestamo(id,Usuario){
            try {
                const user = api.get(`/Usuarios/Usuario/${Usuario}`)
                console.log('Usuario encontrado', user)
            } catch (error) {
                console.log ('No existe este usuario')
                return
            }
            const respuesta =  confirm(`Usted quiere borrar el Prestamo "${id})"? Del Usuario`,user.data.nombre)
            if( respuesta === true ){
                try {
                    api.delete(`/Biblioteca/Prestamos/${id}`)
                    console.log ('Prestamo Borrado')
                    this.BuscarDatos()
                }catch (error) {
                    console.log('Ocurrio un error', error)
                }
            } 
        }
    }    
}
</script>