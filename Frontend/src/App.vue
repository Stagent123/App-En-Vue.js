<template>
  <div class="Recuadro" v-if="!UsuarioStore.cargando">
    <BarraSuperior> </BarraSuperior>
  </div>
  <div>
      <GithhubStatus></GithhubStatus>
  </div>
  <div id="app" class="container mt-4">
    <div v-if="UsuarioStore.autenticado ">
        <div v-if="UsuarioStore.mostrarlogin ">
          
          <IniciarSesion></IniciarSesion>
        </div>
          
    </div>
    
    <router-view></router-view>
  </div>
</template>

<script setup>
import BarraSuperior from './components/BarraSuperior.vue';
import IniciarSesion from './components/IniciarSesion.vue';
import { onMounted } from 'vue';
import { useUsuarioStore } from '@/Api/Store';
import GithhubStatus from './components/GithhubStatus.vue';
const UsuarioStore = useUsuarioStore();

onMounted(() =>{
  UsuarioStore.fetchUser();
})

</script>

<style>
  .Recuadro{
    width: 100%;
    min-height: 60px;
    display: flex;
    flex-direction: row;
    align-items: center;
    gap: 12px;

    background-color: moccasin;
    box-sizing: border-box;
  }

</style>