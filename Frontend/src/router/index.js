import { createRouter, createWebHistory } from "vue-router";
import ListadoUsuarios from "../components/ListadoUsuarios.vue"; 
import HelloWorld from "../components/HelloWorld.vue";
import GithhubStatus from "@/components/GithhubStatus.vue";
import ListadoLibros from "@/components/ListadoLibros.vue";
import ListadoGenero from "@/components/ListadoGenero.vue";
import ListadoInventario from "@/components/ListadoInventario.vue";
import ListadoPrestamo from "@/components/ListadoPrestamo.vue";
import RegistrarPrestamo from "@/components/RegistrarPrestamo.vue";
import RegistarInventario from '@/components/RegistrarInventario.vue'
import RegistrarGenero from "@/components/RegistrarGenero.vue";
import RegistrarLibros from "@/components/RegistrarLibros.vue";
import RegistrarUsuarios from "@/components/RegistrarUsuarios.vue";
const routes = [
    {
        path: '/',
        name: 'Home',
        component: HelloWorld        
    },
    ///Listados 
    {
        path: '/Listado/Usuarios',
        name: 'ListadoUsuarios',
        component: ListadoUsuarios
    },
    {   
        path: '/Listado/Libros',
        name: 'ListadoLibros',
        component: ListadoLibros
    },
    {
        path: '/Listado/Genero',
        name: 'ListadoGenero',
        component: ListadoGenero
    },
    {
        path: '/Github/Status',
        name: 'Githubstatus',
        component: GithhubStatus
    },
    {
        path: '/Listado/Prestamo',
        name: 'ListadoPrestamo',
        component: ListadoPrestamo
    },
    {
        path: '/Listado/Inventario',
        name: 'ListadoInventario',
        component: ListadoInventario
    },
    /// Registrar y Modificar Genero
    { /// Router link con props Generado para Modificar Generos usando el mismo componente registrar
        path: '/Registrar/Genero',
        name: 'RegistrarGenero',
        component: RegistrarGenero,
        props: {modo: 'crear'}
    },
    {
        path: '/Modificar/Genero/:id',
        name: 'ModificarGenero',
        component: RegistrarGenero,
        props: route =>({
            modo: 'editar',
            id: route.params.id
        })
    },
    {
        path: '/Registrar/Libros',
        name: 'RegistrarLibro',
        component: RegistrarLibros,
        props: {modo: 'crear'}
    },
    {  
        path: '/Modificar/Libros/:id',
        name: 'ModificarLibros',
        component: RegistrarLibros,
        props: route =>({
            modo: 'editar',
            id: route.params.id
        })
    },
    {
        path: '/Registrar/Usuarios',
        name: 'RegistrarUsuarios',
        component: RegistrarUsuarios,
        props: { modo: 'crear'}
    },
    {
        path: '/Modificar/Usuarios/:id',
        name: 'ModificarUsuarios',
        component: RegistrarUsuarios,
        props: route => ({
            modo: 'editar',
            id: route.params.id
        })
    },
    {
        path: '/Registrar/Inventario',
        name: 'RegistrarInventario',
        component: RegistarInventario,
        props: {
            modo: 'crear'
        }
    },
    {
        path: '/Modificar/Inventario/:id',
        name: 'ModificarInventario',
        component: RegistarInventario,
        props: route => ({
            modo: 'editar',
            id: route.params.id
        })
    },
    {
        path: '/Registrar/Prestamos',
        name: 'RegistrarPrestamos',
        component: RegistrarPrestamo,
        props: {
            modo: 'crear' 
        }
    },
    {
        path: '/Modificar/Prestamo/:id',
        name: 'ModficarpPrestamo',
        comoponent: RegistrarPrestamo,
        props: route => ({
            modo: 'editar',
            id: route.params.id
        })
    }
]

const router = createRouter({
    history: createWebHistory(process.env.BASE_URL),
    routes
})

export default router