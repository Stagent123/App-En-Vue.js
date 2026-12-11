<template>
    <div class='Principal'>
        <div class="recuadro">
            <div>
                <h1>
                    {{ tituloVista }}
                </h1>
            </div>
        </div>
        <div class="table table-primary">
            <form id="Inventario" @submit.prevent="enviardatos" method="post">
                <table>
                    <thead>
                        <tr>
                            <td>
                                <h2> Datos del Usuario </h2>
                            </td>
                        </tr>
                    </thead>
                    <tbody>
                        <tr>
                            <td>

                            </td>
                        </tr>
                        <tr>
                            <td>
                                <input type="text" v-model="form">
                            </td>
                        </tr>
                    </tbody>
                </table>
            </form>
        </div>
    </div>
</template>

<script>
import useUsuarioStore from "@/Api/Store";
import { api } from "@/servicios/api"

    export default {
        porps: {
            modo: {
                type: String,
                default: 'crear'
            },
            id:{
                type: [String,Number],
                default: null
            }
        },
        data(){
            return{
                form: {
                    Libro: [],
                    cantidad: null,
                    DisponiblePrestamo: false,
                    DisponibleCompra: false
                }
            }
        },
        computed: {
            esModificar(){
                return this.modo === 'editar' && Boolean(this.id)
            },
            tituloVista(){
                return this.esModificar ? 'Modificar Invetario' : 'Registrar Inventario'
            }
        },
        async mounted(){
            if (this.id ){
                this.obtenerDatosGenero()
            }
            this.obtenerLibros()
        },
        methods: {
            volver(){
                this.$router.push('/home');
            },
            async enviardatos(){
                try {
                    const response = await api.post('/Biblioteca/Inventario/',this.form.data)
                    this.Reset();
                    confirm(`Datos obtenidos correctamentem estos son los datos: ${JSON.stringify(response.data)}`)
                    await this.$router.push('/home')
                } catch (error){
                    console.log("error",error);
                }
            },
            Reset(){
                this.form.Libro = '',
                this.form.cantidad = '',
                this.form.DisponibleCompra = '',
                this.form.DisponiblePrestamo = ''
            },
            async obtenerDatos(){
                try{
                    const response = await.get(`/Biblioteca/Inventario/${this.id}`)
                    if (response.data.length>= 1){
                        this.form = response.data;
                        console.log('Datos obtenidos correctamente')
                    }
                    else { 
                        console.log ('No existe ningun dato a mostrar')
                    }
                } catch (error){
                    console.log('error',error)
                }
            },
            async obtenerLibros(){
                try{
                    const response = await api.get('/Biblioteca/Libros')
                    if(response.data.length >= 1){
                        console.log('Se han obtenidos libros')
                    }
                    else {
                        console.log('No se han obtenido Libros Creea alguno....')
                    }
                    
                } catch(error){
                    console.log('Error ',error)
                }
            }
        }

    }
</script>