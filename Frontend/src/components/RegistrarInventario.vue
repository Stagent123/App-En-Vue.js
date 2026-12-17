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
                                <label for='Libros'> Elija un Libro:  </label>
                                <select id='Libros' name='Libros' v-model='form.Libro' > 
                                    <option disabled value="">  </option>
                                    <option v-for="Libro in Libros" :key="Libro.id" :value="Libro"> {{ Libro.titulo}} </option>
                                </select>
                            </td>
                        </tr>
                        <tr>
                            <td>
                                <label for='cantidad'> ingrese la cantidad </label>
                                <input id='cantidad' type="text" v-model="form.cantidad">
                            </td>
                        </tr>
                        <tr>
                            <td>
                                <label for='DisponibleP'>Disponible para Prestamo? </label>
                                <input id='DisponibleP' type='checkbox' v-model='form.DisponiblePrestamo' > 
                            </td>
                        </tr>
                        <tr>
                            <td>
                                <label for='DisponibleV'>DisponibleCompra </label>
                                <input id='DisponibleV' type='checkbox' v-model=form.DisponibleCompra>
                            </td>
                        </tr>
                    </tbody>
                </table>
            </form>
        </div>
    </div>
</template>

<script>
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
                },
                Libros: {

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
                    const response = await api.get(`/Biblioteca/Inventario/${this.id}`)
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
                        this.Libros = response.data
                    }
                    else {
                        console.log('No se han obtenido Libros Cree alguno....')
                    }
                    
                } catch(error){
                    console.log('Error ',error)
                }
            }
        }

    }
</script>