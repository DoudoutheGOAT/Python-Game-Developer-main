import pgzrun
import random

WIDTH = 1000
HEIGHT = 667

online = True

gorilla_alive = True
freshlol_alive = True

freshlol = Actor("freshlol.png")
blue = Actor("blue_skin.png")
creeper = Actor("formal_creeper_skin.png")
funny = Actor("funny_skin.png")
gorilla = Actor("gorilla.png")
moss = Actor("moss_skin.png")
duck = Actor("duck_skin.png")
earth = Actor("earth.png")

enemies = [blue, creeper, funny, moss, duck]

firelist = []
earthlist = []
tornadolist= []
icelist = []

fbactive = False
earth_active = False
#1tornado active
tornadeactive = False
#2ice_spikes active
ice_spikesactive = False

freshlol_health = 10000
gorilla_health = 15000

blue_health = 3000
duck_health = 5000
creeper_health = 10000
funny_health = 5000
moss_health = 5000

def check_enemy_health():
    global enemies
    health_values={
        blue:blue_health,
        duck:duck_health,
        creeper:creeper_health,
        funny:funny_health,
        moss:moss_health
    }
    for enemy in enemies:
            if health_values[enemy] <= 0:
                enemies.remove(enemy)

# Character positions

gorilla.x = 100
gorilla.y = 500

freshlol.x = 100
freshlol.y = 250

blue.x = 900
blue.y = 100

duck.x = 900
duck.y = 250

creeper.x = 750
creeper.y = 300

funny.x = 900
funny.y = 400

moss.x = 900
moss.y = 550


# DRAW

def draw():
    screen.blit("clouds.webp", (0, 0))

    if gorilla_alive:
        gorilla.draw()

    if freshlol_alive:
        freshlol.draw()

    for enemy in enemies:
        enemy.draw()

    screen.draw.text(
        f"Remaining health: {freshlol_health}",
        (freshlol.x, freshlol.y - 50)
    )

    screen.draw.text(
        f"Remaining health: {gorilla_health}",
        (gorilla.x, gorilla.y - 50)
    )

    screen.draw.text(
        f"Remaining health: {creeper_health}",
        (creeper.x, creeper.y - 50)
    )

    screen.draw.text(
        f"Remaining health: {funny_health}",
        (funny.x, funny.y - 50)
    )

    screen.draw.text(
        f"Remaining health: {moss_health}",
        (moss.x, moss.y - 50)
    )

    screen.draw.text(
        f"Remaining health: {blue_health}",
        (blue.x, blue.y - 50)
    )
    
    screen.draw.text(
        f"Remaining health: {duck_health}",
        (duck.x, duck.y - 50)
    )
    for fireball in firelist:
        fireball.draw()
    for earth in earthlist:
        earth.draw()
    for tornado in tornadolist:
         tornado.draw()
    for ice_spikes in icelist:
         ice_spikes.draw()


# UPDATE

def update():
    global freshlol_health
    global gorilla_health
    global freshlol_alive
    global gorilla_alive
    global earth_active

    # Freshlol movement

    if freshlol_alive:

        if keyboard.s:
            freshlol.y += 3

        if keyboard.w:
            freshlol.y -= 3

        if keyboard.d:
            freshlol.x += 3

        if keyboard.a:
            freshlol.x -= 3

        # Fireball attack
        if keyboard.f and not fbactive:
            spawn_fireball()

        if keyboard.e:
            spawn_earth()

        if keyboard.i:
            spawn_ice_spikes()
    # Gorilla movement

    if gorilla_alive:

        if keyboard.down:
            gorilla.y += 2.5

        if keyboard.up:
            gorilla.y -= 2.5

        if keyboard.right:
            gorilla.x += 2.5

        if keyboard.left:
            gorilla.x -= 2.5
        if keyboard.p:
            spawn_tornado()

    # Freshlol collisions

    if freshlol_alive:

        if freshlol.colliderect(creeper):
            freshlol_health -= 1000
            creepermovement()

        if freshlol.colliderect(blue):
            freshlol_health -= 300
            bluemovement()

        if freshlol.colliderect(duck):
            freshlol_health -= 500
            duckmovement()

        if freshlol.colliderect(funny):
            freshlol_health -= 500
            funnymovement()

        if freshlol.colliderect(moss):
            freshlol_health -= 500
            mossmovement()

        if freshlol_health <= 0:
            freshlol_alive = False

    # Gorilla collisions

    if gorilla_alive:

        if gorilla.colliderect(creeper):
            gorilla_health -= 1000
            creepermovement()

        if gorilla.colliderect(blue):
            gorilla_health -= 300
            bluemovement()

        if gorilla.colliderect(duck):
            gorilla_health -= 500
            duckmovement()

        if gorilla.colliderect(funny):
            gorilla_health -= 500
            funnymovement()

        if gorilla.colliderect(moss):
            gorilla_health -= 500
            mossmovement()

        if gorilla_health <= 0:
            gorilla_alive = False
    check_enemy_health()

#3 Earth ATTACK replace the fireball with earth
def spawn_earth():
    global earth_active

    if earth_active:
        return
    earth_active = True

    earth = Actor("earth.png")

    earth.x = freshlol.x
    earth.y = freshlol.y

    earthlist.append(earth)

    distance = 1000
    target = None

    for enemy in enemies:
        
        d = freshlol.distance_to(enemy)

        if d < distance:
            distance = d
            target = enemy
    if target:
        animate(
            earth,
            pos=(target.x, target.y),
            duration=0.95,
            on_finished=lambda: earth_hit(earth, target)
        )
    else:
        remove_earth(earth)

def spawn_fireball():
    global fbactive

    if fbactive:
        return

    fbactive = True

    fireball = Actor("fireball.png")

    fireball.x = freshlol.x
    fireball.y = freshlol.y

    firelist.append(fireball)

    # Find nearest enemy

    distance = 1000
    target = None

    for enemy in enemies:

        d = freshlol.distance_to(enemy)

        if d < distance:
            distance = d
            target = enemy

    if target:

        animate(
            fireball,
            pos=(target.x, target.y),
            duration=0.75,
            on_finished=lambda: fireball_hit(fireball, target)
        )

    else:
        remove_fireball(fireball)
#4 and 5.Repeat it for Tsunami, tornado guys lakshmi

# FIREBALL ATTACK
def spawn_tornado():
    global tornadeactive

    if tornadeactive:
        return

    tornadeactive = True

    tornado = Actor("tornado.png")

    tornado.x = gorilla.x
    tornado.y = gorilla.y

    tornadolist.append(tornado)

    # Find nearest enemy

    distance = 1000
    target = None

    for enemy in enemies:

        d = gorilla.distance_to(enemy)

        if d < distance:
            distance = d
            target = enemy

    if target:

        animate(
            tornado,
            pos=(target.x, target.y),
            duration=1,
            on_finished=lambda: tornado_hit(tornado, target)
        )

    else:
        remove_tornado(tornado)
def spawn_ice_spikes():
    global ice_spikesactive

    if ice_spikesactive:
        return

    ice_spikesactive = True

    ice_spikes = Actor("ice_spikes.png")

    ice_spikes.x = freshlol.x
    ice_spikes.y = freshlol.y

    icelist.append(ice_spikes)

    # Find nearest enemy

    distance = 1000
    target = None

    for enemy in enemies:

        d = freshlol.distance_to(enemy)

        if d < distance:
            distance = d
            target = enemy

    if target:

        animate(
            ice_spikes,
            pos=(target.x, target.y),
            duration=1,
            on_finished=lambda: ice_hit(ice_spikes, target)
        )

    else:
        remove_ice_spikes(ice_spikes)

# FIREBALL COLLISION AND DAMAGE

def fireball_hit(fireball, target):
    global fbactive

    if fireball not in firelist:
        return

    if target in enemies and fireball.colliderect(target):

        if target == blue:
            damage = 750
            update_enemy_health("blue", damage)

        elif target == duck:
            damage = 1000
            update_enemy_health("duck", damage)

        elif target == creeper:
            damage = 1250
            update_enemy_health("creeper", damage)

        elif target == funny:
            damage = 1000
            update_enemy_health("funny", damage)

        elif target == moss:
            damage = 1000
            update_enemy_health("moss", damage)

        # Move enemy after being hit
        target.x = random.randint(50, 900)
        target.y = random.randint(50, 600)

    remove_fireball(fireball)


def remove_fireball(fireball):
    global fbactive

    if fireball in firelist:
        firelist.remove(fireball)

    fbactive = False



def earth_hit(earth, target):
    global earth_active

    if earth not in earthlist:
        return

    if target in enemies and earth.colliderect(target):

        if target == blue:
            damage = 1000
            update_enemy_health("blue", damage)

        elif target == duck:
            damage = 1250
            update_enemy_health("duck", damage)

        elif target == creeper:
            damage = 1500
            update_enemy_health("creeper", damage)

        elif target == funny:
            damage = 1250
            update_enemy_health("funny", damage)

        elif target == moss:
            damage = 1250
            update_enemy_health("moss", damage)

        # Move enemy after being hit
        target.x = random.randint(50, 900)
        target.y = random.randint(50, 600)

    remove_earth(earth)
def ice_hit(ice_spikes, target):
    global ice_spikesactive

    if ice_spikes not in icelist:
        return

    if target in enemies and ice_spikes.colliderect(target):

        if target == blue:
            damage = 2000
            update_enemy_health("blue", damage)

        elif target == duck:
            damage = 2000
            update_enemy_health("duck", damage)

        elif target == creeper:
            damage = 2000
            update_enemy_health("creeper", damage)

        elif target == funny:
            damage = 2000
            update_enemy_health("funny", damage)

        elif target == moss:
            damage = 2000
            update_enemy_health("moss", damage)

        # Move enemy after being hit
        target.x = random.randint(50, 900)
        target.y = random.randint(50, 600)

    remove_ice_spikes(ice_spikes)

def remove_earth(earth):
    global earth_active

    if earth in earthlist:
        earthlist.remove(earth)

    earth_active = False

def remove_ice_spikes(ice_spikes):
    global ice_spikesactive

    if ice_spikes in icelist:
        icelist.remove(ice_spikes)

    ice_spikesactive = False

def remove_tornado(tornado):
    global tornadeactive

    if tornado in tornadolist:
        tornadolist.remove(tornado)

    tornadeactive = False

def tornado_hit(tornado, target):
    global tornadeactive

    if tornado not in tornadolist:
        return

    if target in enemies and tornado.colliderect(target):

        if target == blue:
            damage = 2500
            update_enemy_health("blue", damage)

        elif target == duck:
            damage = 3000
            update_enemy_health("duck", damage)

        elif target == creeper:
            damage = 2500
            update_enemy_helth("creeper", damage)

        elif target == funny:
            damage = 2500
            update_enemy_health("funny", damage)

        elif target == moss:
            damage = 2000
            update_enemy_health("moss", damage)

        # Move enemy after being hit
        target.x = random.randint(50, 900)
        target.y = random.randint(50, 600)

    remove_tornado(tornado)

    
# ENEMY HEALTH

def update_enemy_health(enemy_name, damage):
    global blue_health
    global duck_health
    global creeper_health
    global funny_health
    global moss_health

    if enemy_name == "blue":
        blue_health -= damage

    elif enemy_name == "duck":
        duck_health -= damage

    elif enemy_name == "creeper":
        creeper_health -= damage

    elif enemy_name == "funny":
        funny_health -= damage

    elif enemy_name == "moss":
        moss_health -= damage


# HEALING

def fresh_healing():
    global freshlol_health

    if freshlol_alive:
        freshlol_health = min(10000, freshlol_health + 500)


def gorilla_healing():
    global gorilla_health

    if gorilla_alive:
        gorilla_health = min(15000, gorilla_health + 500)


clock.schedule_interval(fresh_healing, 3)
clock.schedule_interval(gorilla_healing, 3.5)


# ENEMY MOVEMENT

def creepermovement():
    if online and creeper in enemies:
        creeper.x = random.randint(50, 900)
        creeper.y = random.randint(50, 600)


def bluemovement():
    if online and blue in enemies:
        blue.x = random.randint(50, 900)
        blue.y = random.randint(50, 600)


def duckmovement():
    if online and duck in enemies:
        duck.x = random.randint(50, 900)
        duck.y = random.randint(50, 600)


def funnymovement():
    if online and funny in enemies:
        funny.x = random.randint(50, 900)
        funny.y = random.randint(50, 600)


def mossmovement():
    if online and moss in enemies:
        moss.x = random.randint(50, 900)
        moss.y = random.randint(50, 600)


# SCHEDULE ENEMY MOVEMENT

clock.schedule_interval(creepermovement, 3)
clock.schedule_interval(bluemovement, 1.5)
clock.schedule_interval(duckmovement, 2)
clock.schedule_interval(funnymovement, 2)
clock.schedule_interval(mossmovement, 2)


pgzrun.go()