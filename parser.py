'''Reads the gameboard from linkedin and outputs a board and queen list
in the format required for solver.py.
read_board reads the board + regions; write_to_board clicks the solver's queens in.'''
import math
import os
import re

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from base import Board, Cell, Queen

GAME_URL = "https://www.linkedin.com/games/queens/"
PROFILE_DIR = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "queenie_chrome_profile")
CELL_SELECTOR = "[data-cell-idx]"
CELL_LABEL_RE = re.compile(r'aria-label="[\w ]+ of color ([^,"]+), row (\d+), column (\d+)"')
WAIT_SECONDS = 100


def open_game() -> WebDriver:
    '''Launches Chrome with a persistent profile, loads the game and waits for the grid.'''
    options = webdriver.ChromeOptions()
    options.add_argument(f"--user-data-dir={PROFILE_DIR}")
    driver = webdriver.Chrome(options=options)
    driver.get(GAME_URL)
    WebDriverWait(driver, WAIT_SECONDS).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, CELL_SELECTOR))
    )
    return driver


def get_html(driver: WebDriver) -> str:
    '''Returns the rendered page source (after JS has run).'''
    return driver.page_source


def extract_board(html: str) -> dict:
    '''Extracts only the key board details from the html:
    {"size": int, "cells": 2D list (cells[row][col]) of Cell objects}
    Each cell has aria-label="<State> of color <Name>, row r, column c" (1-indexed).
    Colour names are mapped to region ids 0..size-1 in order of first appearance.'''
    matches = CELL_LABEL_RE.findall(html)
    size = math.isqrt(len(matches))
    if not matches or size * size != len(matches):
        raise ValueError(f"Expected a square grid of cells, found {len(matches)}")

    region_ids: dict[str, int] = {}
    cells = [[None] * size for _ in range(size)]
    for color, row, col in matches:
        region = region_ids.setdefault(color, len(region_ids))
        r, c = int(row) - 1, int(col) - 1
        cells[r][c] = Cell(region, r, c)
    return {"size": size, "cells": cells}


def read_board(details: dict) -> Board:
    '''Builds a Board from the details returned by extract_board.'''
    board = Board(details["size"])
    board.cells = details["cells"]
    return board


def write_to_board(driver: WebDriver, queens_list: list[Queen]) -> None:
    '''Takes the queens list output by the solver and clicks them into the site.'''
    size = len(driver.find_elements(By.CSS_SELECTOR, CELL_SELECTOR))
    size = math.isqrt(size)
    for queen in queens_list:
        idx = queen.row * size + queen.col
        click_cell(driver.find_element(By.CSS_SELECTOR, f"[data-cell-idx='{idx}']"))


def click_cell(element) -> None:
    '''Places a queen on one cell. Cells cycle empty -> cross -> queen, so two clicks.'''
    element.click()
    element.click()



def get_board():
    driver = open_game()
    html = get_html(driver)
    board_details = extract_board(html)
    board = read_board(board_details)
    #print(board.size)
    return board, driver