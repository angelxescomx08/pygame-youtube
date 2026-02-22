import pygame
import sys
import random

# --- Configuración ---
WIDTH = 1200
HEIGHT = 600
FPS = 60
BACKGROUND = (20, 20, 20)

pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini p5 con pygame")
clock = pygame.time.Clock()

# --- Variables globales ---
frame_count = 0

numberItems = 1000

arr = random.sample(range(1,numberItems+1),numberItems)
width_per_rectangle = WIDTH / len(arr)
height_scale = .5


def draw_rectangle(x,y,height, color = (255, 255, 255)):
    pygame.draw.rect(
        screen, 
        color, 
        (x, y + HEIGHT - height, width_per_rectangle, height)
    )
    

def draw_rectangles(highlated_rectangles):
    screen.fill((20, 20, 20))
    for index, height in enumerate(arr):
        draw_rectangle(
            index * width_per_rectangle,
            0,
            height * height_scale,
            (255,0,0) if index in highlated_rectangles else (255, 255, 255)
        )
        
def bubbleSort(arr):
    n = len(arr)
    
    # Traverse through all array elements
    for i in range(n):
        swapped = False

        # Last i elements are already in place
        for j in range(0, n-i-1):

            # Traverse the array from 0 to n-i-1
            # Swap if the element found is greater
            # than the next element
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
                swapped = True
                draw_rectangles([j,j+1])
                pygame.display.flip()
                pygame.time.delay(5)
                pygame.event.pump()
        if (swapped == False):
            break
        
# partition function
def partition(arr, low, high):
    
    # choose the pivot
    pivot = arr[high]
    
    # index of smaller element and indicates 
    # the right position of pivot found so far
    i = low - 1
    
    # traverse arr[low..high] and move all smaller
    # elements to the left side. Elements from low to 
    # i are smaller after every iteration
    for j in range(low, high):
        if arr[j] < pivot:
            i += 1
            swap(arr, i, j)
    
    # move pivot after smaller elements and
    # return its position
    swap(arr, i + 1, high)
    return i + 1

# swap function
def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]
    draw_rectangles([j,j])
    pygame.display.flip()
    pygame.time.delay(5)
    pygame.event.pump()

# the QuickSort function implementation
def quickSort(arr, low, high):
    if low < high:
        
        # pi is the partition return index of pivot
        pi = partition(arr, low, high)
        
        # recursion calls for smaller elements
        # and greater or equals elements
        quickSort(arr, low, pi - 1)
        quickSort(arr, pi + 1, high)
        
def bogosort(arr):
    while arr != sorted(arr):
        random.shuffle(arr)
        draw_rectangles([])
        pygame.display.flip()
        pygame.time.delay(5)
        pygame.event.pump()
        

# --- Setup (se ejecuta una vez) ---
def setup():
    quickSort(arr, 0, numberItems-1)
    pass


# --- Draw (se ejecuta cada frame) ---
def draw():
    pass


# --- Loop principal ---
def main():
    setup()
    running = True

    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

        draw()
        pygame.display.flip()

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()