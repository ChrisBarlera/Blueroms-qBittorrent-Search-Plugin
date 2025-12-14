# Blueroms-qBittorrent-Search-Plugin

A simple (and incomplete) plugin for qBittorrent to search and capture magnet links from Blueroms website

- The plugin searches through all platforms at the same time and it is not possible to parametrize the filter through qBittorrent's categories
- The website does not contain seeders and leechers data

This repository contains a `local_testing` folder for testing the fetching data process without running inside qBittorrent. Just run the `test.py` script and see the results.
P.S: I recognize that this way of testing is not the best but it was good enough for me to be able to build this plugin.


## Installation

To install it you can download the `blueroms.py` and use the "Local File" plugin installation manager from qBittorrent. Alternatively you can specify the code's url from this GitHub repository.


## Usage

After installation you can use it just as you would with any other plugin.

You won't be able to pre-filter the platform that you want to search, so a search such as `Resident Evil 4` will return the Gamecube, PS2, Wii and whatever other version that`s available. You can use the filter from qBittorrent's UI if you want to filter the results *after* searching.
