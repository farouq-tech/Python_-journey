import tkinter as tk
import sys

current_task = None
current_checkpoint = None

pending_buttons_data = []
auto_transition_target = None

root = tk.Tk()
root.title("Reactor 4 Terminal")
root.geometry("900x650")
root.configure(bg="black")

main_text = tk.Text(root, wrap="word", height=22, width=80,
                    bg="black", fg="#00FF00", font=("Courier", 13, "bold"), bd=0)
main_text.pack(pady=20, padx=20)

button_frame = tk.Frame(root, bg="black")
button_frame.pack(pady=10)


def render_buttons():
    for text, command in pending_buttons_data:
        btn = tk.Button(button_frame, text=text, command=lambda c=command: wait_then_go(c), width=55, height=2, bg="#222222",
                        fg="#00FF00", font=("Courier", 10), activebackground="#00FF00", activeforeground="black", relief="flat")
        btn.pack(pady=5)
    pending_buttons_data.clear()


def wait_then_go(next_scene_function):
    clear_buttons()
    root.after(1000, next_scene_function)


def append_char(text, index):
    global current_task
    if index < len(text):
        main_text.insert(tk.END, text[index])
        main_text.see(tk.END)
        current_task = root.after(40, append_char, text, index + 1)
    else:
        if pending_buttons_data:
            render_buttons()
        elif auto_transition_target:
            create_button("Continue...", auto_transition_target)
            render_buttons()


def show_slow_text(text):
    global current_task, auto_transition_target

    clear_buttons()
    auto_transition_target = None

    if current_task is not None:
        root.after_cancel(current_task)
        current_task = None

    main_text.delete(1.0, tk.END)
    append_char(text, 0)


def schedule_transition(next_scene_func):
    global auto_transition_target
    auto_transition_target = next_scene_func


def clear_buttons():
    for widget in button_frame.winfo_children():
        widget.destroy()


def create_button(text, command):
    pending_buttons_data.append((text, command))


def exit_game():
    root.destroy()
    sys.exit()


def load_last_checkpoint():
    if current_checkpoint:
        current_checkpoint()
    else:
        scene1()


def scene_sacrifice_ending():
    txt = """
You shove Yuvchenko and the injured man through the breach.
You grab the heavy steel door. It's jammed. It requires a human anchor.

"GO!" you scream. "GET HIM OUT!"

Yuvchenko looks at you one last time, terror in his eyes, before dragging the man into the clean air.
You slam your shoulder against the door, holding it open for the airflow, but sealing yourself inside the ruin.

The silence returns. 
The radiation tears through you, atom by atom, but you do not let go.

The world may never know your name. But because of you, the sun will rise tomorrow.

YOU ARE THE SHIELD BETWEEN HUMANITY AND THE ABYSS.

LEGACY: ETERNAL.
"""
    show_slow_text(txt)
    create_button("Quit Game", exit_game)


def scene_death_radiation_hall():
    txt = """
You sprint down the North Corridor, hoping to cut time.
The air here is shimmering, thick with dust.
You see black blocks on the floor. Graphite.
You step over one.

Suddenly, your face flushes hot. Your stomach twists violently.
You collapse, your vision turning to static.
You walked directly into a 15,000 Roentgen field.
Your DNA unravels in seconds.

Y O U   H A V E   D I E D
"""
    show_slow_text(txt)
    create_button("Try Again", load_last_checkpoint)


def scene_death_steam():
    txt = """
You try to navigate the lower pipe decks.
The water here is knee-deep. It's warm.
Too warm.

A pipe overhead bursts.
It isn't just water. It is radioactive steam superheated to 300 degrees.
It fills the narrow walkway instantly.
There is nowhere to run.

Y O U   H A V E   D I E D
"""
    show_slow_text(txt)
    create_button("Try Again", load_last_checkpoint)


def scene_death_electrocution():
    txt = """
You try to run through the water, timing your movement with the swinging cable.
You miscalculate by a fraction of a second.

The cable hits the water.
6,000 volts of electricity surge through the puddle—and through you.
Your muscles lock up instantly. The lights go out.

Y O U   H A V E   D I E D
"""
    show_slow_text(txt)
    create_button("Try Again", load_last_checkpoint)


def scene_death_brute_force():
    txt = """
You grab the steel bars with your bare hands and pull.

MISTAKE.

The metal is radiating heat like a furnace. It isn't just hot—it is neutron-activated steel.
Your skin blisters instantly. The pain is white-hot. 
You let go, but the damage is done. The radiation burns go deep into the bone.

You collapse from the shock.

Y O U   H A V E   D I E D
"""
    show_slow_text(txt)
    create_button("Try Again", load_last_checkpoint)


def scene_second_obstacle_success():
    txt = """
You balance carefully on the pipes, inching along the wall.
Below you, the water sizzles and pops as the live wire strikes it.

You reach the dry concrete on the other side.
Sasha is waiting for you at the blast door.

He grabs your shoulder, his eyes wide and unfocused.
"I saw the lower levels," he whispers. "The water... it's glowing, Anatoly. It's glowing blue."

He shudders, looking at his own boots.
"Keep your feet dry. Promise me."

He runs off toward the medical bay. You are alone again.
"""
    show_slow_text(txt)
    schedule_transition(scene4_reunion)


def scene_second_obstacle():
    global current_checkpoint
    current_checkpoint = scene_second_obstacle

    txt = """
You and Sasha move deeper into the corridor.
Suddenly, you stop.

The path ahead is flooded.
A high-voltage cable has snapped from the ceiling. It is swinging back and forth like a pendulum, sparking violently every time it touches the water.

You need to get across.
"""
    show_slow_text(txt)
    create_button("Sprint through the water (Time it right)",
                  scene_death_electrocution)
    create_button("Climb the dry pipes on the wall (Slow & Careful)",
                  scene_second_obstacle_success)


def scene_friend_rescue_action():
    txt = """
You grab the yellow lever and yank it down hard.
Hydraulics hiss. The gate slides open just enough.

Sasha squeezes through, coughing. "I thought I was dead," he gasps. "Thank you."

He points down the hall. "We have to keep moving."
"""
    show_slow_text(txt)
    schedule_transition(scene_second_obstacle)


def scene_friend_discovery():
    global current_checkpoint
    current_checkpoint = scene_friend_discovery

    txt = """
You run into the Cable Corridor. It is dark.
You find Sasha trapped behind a heavy security gate that has slammed shut.
 "The door is jammed! I can't get out!"

The ceiling is groaning. It's going to collapse soon.

You see a Yellow Emergency Release Lever on the wall nearby.
"""
    show_slow_text(txt)
    create_button("Pull the Emergency Release Lever",
                  scene_friend_rescue_action)
    create_button("Pull the bars open with your hands",
                  scene_death_brute_force)


def scene_final_choice():
    txt = """
--- THE EXIT ---

You find the pump operator, trapped under a collapsed beam.
Yuvchenko helps you lift it. The man is alive, but barely.

The exit is ahead, but the automatic blast door is malfunctioning.
It keeps slamming shut.
Someone needs to hold the manual override lever down inside the room to keep the door open so the others can carry the wounded man out.
"""
    show_slow_text(txt)
    create_button("Hold the door open", scene_sacrifice_ending)


def scene5_choice_safe():
    txt = """
You look at the glowing blue water.
You remember Sasha's trembling voice: "It's glowing blue... keep your feet dry."

You make the right choice.
You climb the maintenance gantry, staying above the flooded floor.
The radiation meter is screaming, but you are moving fast.
You see a flashlight beam ahead. It's Yuvchenko.
"""
    show_slow_text(txt)
    schedule_transition(scene_final_choice)


def scene5_choice_death():
    scene_death_steam()


def scene5():
    global current_checkpoint
    current_checkpoint = scene5

    txt = """
--- Finding The Survivor ---

You and Yuvchenko reach the pump room.
It is a ruin of twisted metal and hissing steam.
Water is rising on the floor. It glows with a faint, blue light.

You need to cross to the other side to find the survivor.
"""
    show_slow_text(txt)
    create_button("Wade through the water (Direct Path)", scene5_choice_death)
    create_button("Climb the upper gantry (Slow Path)", scene5_choice_safe)


def scene4_reunion():
    txt = """
You leave the cable corridor and stumble into the main hallway.
You collide with a large man in a white uniform. It's Yuvchenko.

He is holding a heavy flashlight. He looks pale.
"I heard shouting," he yells over the alarms. "Someone is trapped near the main pumps! I think it's Degtyarenko!"

You nod. You are ready.
"""
    show_slow_text(txt)
    schedule_transition(scene5)


def scene3_choice_safe():
    scene_friend_discovery()


def scene3_choice_death():
    scene_death_radiation_hall()


def scene3():
    global current_checkpoint
    current_checkpoint = scene3

    txt = """
--- THE DECISION ---

You are in the hallway. The dust is choking.
You need to find the others.

To the Left: The Turbine Hall. It's faster, but the roof looks collapsed.
To the Right: The Cable Corridor. It's longer, but structurally intact.
"""
    show_slow_text(txt)
    create_button("Run through the Turbine Hall", scene3_choice_death)
    create_button("Take the Cable Corridor", scene3_choice_safe)


def scene2_horror():
    txt = """
The shockwave knocks you to the floor.
The lights die. The emergency red lights flicker on.
Dust falls from the ceiling like heavy snow.

Suddenly, the blast door bursts open.
Perevozchenko stumbles in. His face is white.

He screams: "THE REACTOR IS OPEN! THE CORE IS GONE!"

He doubles over and vomits violently on the floor.
The smell of ozone—of pure electricity—fills the air.
"""
    show_slow_text(txt)
    create_button("Get up and help", scene3)


def scene1_inevitable():
    txt = """
You act immediately.

A low rumble vibrates through the floor.
The control rods jam.
The power output spikes: 300MW... 1500MW... 30,000MW.

The floor jumps beneath your feet.
"""
    show_slow_text(txt)
    schedule_transition(scene2_horror)


def scene1():
    global current_checkpoint
    current_checkpoint = scene1

    txt = """
April 26, 1986. 01:23:35.
Control Room 4.

The test is going wrong. The power is too low.
Akimov is shouting orders. Toptunov's hands are shaking over the dials.
The computer shows critical instability.

You are at the auxiliary panel. You must act.
"""
    show_slow_text(txt)
    create_button("Press AZ-5 (Emergency Scram)", scene1_inevitable)
    create_button("Try to manually lower the rods", scene1_inevitable)


def start_menu():
    txt = """
April 26, 1986. 01:23 AM.
V.I. Lenin Nuclear Power Plant.
Pripyat, Ukrainian SSR.

=== CHERNOBYL ===
Unit 4

The night shift was supposed to be routine. A safety test. A simple shutdown.
But the air feels heavy. The hum of the turbines is uneven.

You are a senior control room engineer.
And you know, deep in your gut, that something is terribly wrong.
"""
    show_slow_text(txt)
    create_button("Begin Shift", scene1)


def game():
    start_menu()


game()
root.mainloop()
