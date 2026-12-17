<template>
    <div class="recuadro"> 
        <div class="objetosRecuadroderecha" style="padding: 10px;margin-right: 10px;">
            <router-link to="/home" class="btn btn-primary me-2"> Inicio/Home </router-link>
        </div>
            <div class="derechaobjetos">
                <div class="objetosRecuadro">
                <div class="dropdown">
                    <button class="btn btn-primary dropdown-toggle" type="button" id="Libro" data-bs-toggle="dropdown" aria-expanded="false">
                        Libros
                    </button>
                    <ul class="dropdown-menu" aria-labelledby="Libros">
                        <li>
                            <router-link :to="{ name: 'RegistrarLibro' }" class="btn btn-primary me-2"> Registrar Libro </router-link>
                        </li>
                        <li>
                            <router-link :to="{ name: 'ListadoLibros'}" class="btn btn-primary me-2"> Listar Libros  </router-link>
                        </li>
                    </ul>
                </div>
            </div>
            <div class="objetosRecuadro"> 
                <div class="dropdown">
                    <button class="btn btn-primary dropdown-toggle" type="button" id="Inventario" data-bs-toggle="dropdown" aria-expanded="false">
                        Inventario
                    </button>
                    <ul class="dropdown-menu" aria-labelledby="">
                        <li>
                            <router-link :to="{name: 'RegistrarInventario'}" class="btn btn-primary me-2"> Registrar Inventario  </router-link>
                        </li>
                        <li>
                            <router-link :to="{name: 'ListadoInventario'}" class="btn btn-primary me-2"> Listar Inventario  </router-link>
                        </li>
                    </ul>
                </div>
            </div>
            <div class="objetosRecuadro"> 
                <div class="dropdown">
                    <button class="btn btn-primary dropdown-toggle" type="button" id="Compras" data-bs-toggle="dropdown" aria-expanded="false">
                        Compras
                    </button>
                    <ul class="dropdown-menu" aria-labelledby="">
                        <li>
                            <button type='button' @click="CrearCarrito" class="btn btn-primary me-2"> Hacer Compra </button>
                        </li>
                    </ul>
                </div>
            </div>
            <div class="objetosRecuadro"> 
                <div class="dropdown">
                    <button class="btn btn-primary dropdown-toggle" type="button" id="Prestamos" data-bs-toggle="dropdown" aria-expanded="false">
                        Prestamos
                    </button>
                    <ul class="dropdown-menu" aria-labelledby="">
                        <li>
                            <router-link :to="{name:'RegistrarPrestamos'}" class="btn btn-primary me-2"> Solicitar Prestamo </router-link>
                        </li>
                        <li>
                            <router-link :to="{name:'ListadoPrestamo'}" class="btn btn-primary me-2"> Listar Prestamos </router-link>
                        </li>
                    </ul>
                </div>
            </div>
            <div class="objetosRecuadro"> 
                <div class="dropdown">
                    <button class="btn btn-primary dropdown-toggle" type="button" id="" data-bs-toggle="dropdown" aria-expanded="false">
                        Usuario
                    </button>
                    <ul class="dropdown-menu" aria-labelledby="">
                        <li>
                            <router-link :to="{name: 'RegistrarUsuarios'}" class="btn btn-primary me-2 "> Registrar Usuarios </router-link>
                        </li>
                        <li>
                            <router-link :to="{name: 'ListadoUsuarios'}" class="btn btn-primary me-2"> Listar Usuarios </router-link>
                        </li>
                    </ul>
                </div>
            </div>           
        </div>
</div>
</template>

<script>
import { api } from "@/servicios/api"
import {useUsuarioStore} from "@/Api/Store";
export default{
    methods:{
        async CrearCarrito(){
            const UsuarioStore  = useUsuarioStore()
            const usuario = UsuarioStore.fetchUser()
            if(UsuarioStore.Carrito === false){   
                try{
                    const response = await api.post('/Compras/Carrito', usuario.id)
                    console.log('Carrito creado', response)
                    UsuarioStore.CrearCarrito()
                    this.$router.push('/Carrito')
                } catch(error){
                    console.log('Error', error)
                }
            }
        }
    }
}
</script>

<style>
    .recuadro {
        width: 100%;
        min-height: 60px;
        display: flex;
        flex-direction: row;
        justify-content: space-between;
        align-items: center;
        gap: 12px;
        padding: 10px 16px;
        background-color: moccasin;
        box-sizing: border-box;
    }

.objetosRecuadro{
    display: flex;
    gap: 12px;
    align-items: right;

}

.objetosRecuadroderecha{
    display: flex;
    gap: 12px;
    align-items: right;
}

.derechaobjetos{
    display: flex;
    margin-left:87%;
}

    .dropdown {
        padding: 10px;
        margin-right: 10px
    }
</style>