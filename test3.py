#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
@File    :   minimal_imgui_sdl.py
@Time    :   2025/04/18 12:31:10
"""

import sys
import threading

import OpenGL.GL as gl
import sdl2
from imgui_bundle import imgui
from imgui_bundle.python_backends.sdl_backend import SDL2Renderer
import multiprocessing


def impl_sdl_init():
    """Inits for sdl stuff"""

    sdl2.SDL_Init(sdl2.SDL_INIT_VIDEO)

    sdl2.SDL_GL_SetAttribute(sdl2.SDL_GL_CONTEXT_MAJOR_VERSION, 3)
    sdl2.SDL_GL_SetAttribute(sdl2.SDL_GL_CONTEXT_MINOR_VERSION, 3)
    sdl2.SDL_GL_SetAttribute(
        sdl2.SDL_GL_CONTEXT_PROFILE_MASK, sdl2.SDL_GL_CONTEXT_PROFILE_CORE
    )

    window = sdl2.SDL_CreateWindow(
        b"Threaded",
        sdl2.SDL_WINDOWPOS_CENTERED,
        sdl2.SDL_WINDOWPOS_CENTERED,
        300,
        200,
        sdl2.SDL_WINDOW_OPENGL | sdl2.SDL_WINDOW_RESIZABLE | sdl2.SDL_WINDOW_SHOWN,
    )
    if not window:
        print("Could not initialize Window")
        sys.exit(1)

    glcontext = sdl2.SDL_GL_CreateContext(window)
    if glcontext is None:
        print("Error: Cannot create OpenGL Context!")
        sys.exit(1)

    sdl2.SDL_GL_MakeCurrent(window, glcontext)

    return window, glcontext


def task_thread():
    """This will be threaded, please check if this also works in MacOS"""

    window, glcontext = impl_sdl_init()

    imgui.create_context()
    impl = SDL2Renderer(window)

    running = True
    while running:

        event = sdl2.SDL_Event()
        while sdl2.SDL_PollEvent(event) != 0:
            if event.type == sdl2.SDL_QUIT:
                running = False
                break
            # Just some quality of life enhancements, namely quitting via keypress
            if event.type == sdl2.SDL_KEYDOWN:
                if event.key.keysym.sym in [sdl2.SDLK_ESCAPE, sdl2.SDLK_q]:
                    running = False
                    break

            impl.process_event(event)

        impl.process_inputs()

        imgui.new_frame()
        imgui.text("Hallo Welt!")

        gl.glClearColor(0.0, 0.0, 0.0, 1)
        gl.glClear(gl.GL_COLOR_BUFFER_BIT)

        imgui.render()
        impl.render(imgui.get_draw_data())

        sdl2.SDL_GL_SwapWindow(window)

    sdl2.SDL_GL_DeleteContext(glcontext)
    sdl2.SDL_DestroyWindow(window)
    sdl2.SDL_Quit()


if __name__ == "__main__":

    # Dry run
    # task_thread()

    # my_thread = threading.Thread(target=task_thread)
    my_thread = multiprocessing.Process(target=task_thread)
    my_thread.start()

    # If you want to test the behavior of another imgui instance, here you go
    # my_other_thread = threading.Thread(target=task_thread)
    my_other_thread = multiprocessing.Process(target=task_thread)
    my_other_thread.start()

    # Do other stuff
    print("This outputs while thread is going on")

    # my_thread.join()
    # my_other_thread.join()

    print("This outputs after the end of thread")