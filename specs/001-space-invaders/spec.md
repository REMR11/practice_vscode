# Especificacion de funcionalidad: Space Invaders

**Carpeta de feature**: `specs/001-space-invaders/`
**Estado**: Aprobada
**Creada**: 2026-06-23

> Especificacion retroactiva del juego ya implementado. Describe el QUE y el
> PORQUE del comportamiento existente, para que sirva de base al flujo SDD.

## Resumen

Juego arcade de naves al estilo "Space Invaders" para escritorio. La persona
jugadora controla una nave, dispara a enemigos que la persiguen y avanza por
10 niveles de dificultad progresiva, obteniendo poderes temporales y
compitiendo contra su mejor puntuacion local.

## Historias de usuario

- Como jugador quiero mover mi nave con teclado para esquivar enemigos.
- Como jugador quiero disparar apuntando con el mouse para destruir enemigos.
- Como jugador quiero superar niveles cada vez mas dificiles para sentir
  progresion.
- Como jugador quiero recibir poderes temporales al subir de nivel para variar
  la jugabilidad.
- Como jugador quiero que se guarde mi mejor puntuacion para superarme.
- Como jugador quiero pantallas claras de inicio y fin para saber como jugar y
  como reiniciar.

## Requisitos funcionales

- **RF-001**: La ventana es de 960x720 y el juego corre a 60 FPS.
- **RF-002**: El jugador se mueve con WASD o flechas, limitado a la pantalla.
- **RF-003**: El jugador dispara con clic izquierdo o barra espaciadora,
  apuntando hacia la posicion del mouse, con un enfriamiento entre disparos.
- **RF-004**: El jugador tiene 4 de vida e invulnerabilidad temporal tras
  recibir dano; queda en game over al llegar a 0.
- **RF-005**: Los enemigos aparecen desde los bordes y persiguen al jugador;
  en niveles altos (9-10) su movimiento es agresivo (oscilante y con pulsos de
  velocidad).
- **RF-006**: Existen 10 niveles con parametros crecientes de cantidad de
  enemigos, frecuencia de aparicion, velocidad y multiplicador de puntos.
- **RF-007**: Se sube de nivel al alcanzar el numero de eliminaciones
  requerido del nivel; el nivel 10 es el maximo.
- **RF-008**: Cada subida de nivel otorga un poder temporal segun el nivel:
  proyectiles rapidos, escudo, disparo multiple o cadencia mejorada.
- **RF-009**: Cada enemigo destruido suma puntos segun el multiplicador del
  nivel.
- **RF-010**: La mejor puntuacion se persiste en `highscore.txt` y se muestra
  durante el juego y en game over.
- **RF-011**: Hay tres pantallas: inicio (instrucciones, ENTER para empezar),
  juego (HUD con nivel, puntos, objetivo, poder y vida) y game over (resumen y
  R/ENTER para reiniciar).
- **RF-012**: ESC sale del juego en cualquier momento; cerrar la ventana
  tambien.

## Requisitos no funcionales

- **RNF-001**: La logica de reglas/geometria es determinista y testeable sin
  abrir una ventana (sin dependencia de Pygame).
- **RNF-002**: La aleatoriedad usa un `random.Random` inyectable.
- **RNF-003**: El bucle mantiene 60 FPS objetivo con delta-time para
  independencia del framerate.

## Criterios de aceptacion

- [ ] El juego arranca en la pantalla de inicio y comienza con ENTER.
- [ ] El jugador se mueve y dispara segun RF-002 y RF-003.
- [ ] Se progresa de nivel y se otorgan poderes segun RF-007 y RF-008.
- [ ] El game over muestra puntuacion, nivel y mejor puntuacion persistida.
- [ ] `python -c "from space_invaders import GameManager"` importa sin abrir
      ventana.

## Fuera de alcance

- Multijugador, sonido, sprites/animaciones y ranking online.
- Cambios de balance o nuevas mecanicas respecto al comportamiento actual.
