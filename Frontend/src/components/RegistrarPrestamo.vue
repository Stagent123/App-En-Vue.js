<template>
    <div>
        <form> 
            <table>
                <thead>
                </thead>
                <tbody>
                    <tr>
                        <td>
                            <input type="text" v-model="form.id"> 
                        </td>
                        <td>
                            <input type="text" v-model="form.idPrestamo">
                        </td>
                        <td>
                            <input type="text" v-model="form.idUsuario">
                        </td>
                        <td v-if="esModificar"> 
                            <input type="date" v-model="form.FechaRegreso">
                        </td>
                        <td v-if="esModificar"> 
                            <input type="date" v-model="form.Fecha_Maxima">
                        </td >
                        <td v-if="esModificar"> 
                            <input type="checkbox" v-model="form.Regresado">
                        </td>

                    </tr>
                </tbody>
            </table>
        </form>
    </div>
    </template>


<script>
import { api } from '@/servicios/api';
export default {
    name: 'RegistrarPrestamo',
    props:{
        modo: {
            type:String,
            default: 'crear'
        },
        id: {
            type: [String,Number],
            default: null
        }
    },
    data(){
        return{
            form: {
                id: '',
                idPrestamo:'',
                idUsuario:'',    
                FechaRegreso: '',
                Fecha_Maxima: '',
                Regresado : false 
            }
        }
    },
    computed:{
        esModificar(){
                return this.modo === 'editar' && Boolean(this.id);
            },
        tituloVista(){
                return this.esModificar ? 'Modificar Genero' : 'Registrar Genero'
            }
    },
    async mounted() {

    },
    methods: {
        async enviarDatos(){
            try{
                const response = await api.post('/Biblioteca/Prestamos')
                this.form = {
                    id: response.data.id,
                    idPrestamo: response.data.idPrestamo,
                    idUsuario: response.data.idUsuario,  
                    FechaRegreso: response.data.FechaRegreso,
                    Fecha_Maxima: response.data.Fecha_Maxima,
                    Regresado: response.data.Regresado 
                }
                console.log("Datos Enviados", response)
            } catch (error){
                console.log("Error",error)
            }
        },
        Reset(){
            if(this.esModificar){
                this.form.FechaRegreso = '',
                this.form.Fecha_Maxima = '',
                this.form.Regresado = false
            }else{
                this.form.id = '',
                this.form.idPrestamo= '',
                this.form.idUsuario= '' 
            }
                       
        },
        async obtenerDatos(){
            try{
                const response = await api.get(`/Biblioteca/Prestamos/${this.id}`)
                const data = response.data
                if(data &&  typeof data === 'object'){
                    this.form = {
                        id: data.id,
                        idPrestamo: data.idPrestamo,
                        idUsuario: data.idUsuario,  
                        FechaRegreso: data.FechaRegreso,
                        Fecha_Maxima: data.Fecha_Maxima,
                        Regresado: data.Regresado 
                    }

                    console.log('Datos obtenidos Correctamente')
                }
            } catch(error){
                console.log('error',error)
            }
        }
    }

}


</script>