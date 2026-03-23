# Civil War - Retro Strategy (Python GUI Game)

A turn-based strategy game inspired by early computer war simulations
from the 1970s.\
Players allocate resources each turn to influence the outcome of major
battles in a simplified Civil War campaign.

------------------------------------------------------------------------

# Part 1: Design Document

## 1. Overview

This game is inspired by early computer strategy titles where players
manage limited resources to influence battle outcomes. The design
focuses on:

-   Simplicity of input (percentage allocation)
-   Emergent outcomes from random + strategic factors
-   Campaign-level decision making (not tactical movement)

The player competes against an AI opponent over a fixed number of turns
representing historical battles.

------------------------------------------------------------------------

## 2. Core Design Goals

-   Accessible Strategy: Easy to learn, difficult to master
-   Replayability: Random factors ensure different outcomes each game
-   Historical Flavor: Inspired by Civil War campaigns without strict
    simulation
-   Low Complexity UI: Simple sliders and text feedback

------------------------------------------------------------------------

## 3. Game Loop

Each turn follows this sequence:

1.  Player allocates:

    -   Troops %
    -   Food %
    -   Ammo %
    -   Money %

2.  AI generates its own allocation

3.  Battle is resolved:

    -   Strength calculated
    -   Random modifiers applied
    -   Outcome determined

4.  Results applied:

    -   Troop losses
    -   Morale changes
    -   Territory shifts
    -   Resource consumption

5.  Next turn begins

------------------------------------------------------------------------

## 4. Resource System

### Player Resources

  Resource         Purpose
  ---------------- ----------------------------------
  Troops           Core combat strength
  Food             Sustains army, reduces penalties
  Ammo             Increases combat effectiveness
  Money            Supports logistics and recovery
  Morale           Modifies overall effectiveness
  Victory Points   Determines campaign success

------------------------------------------------------------------------

## 5. Battle Resolution

Battle outcome is calculated using:

Total Strength = (Troop Allocation × weight) + (Food Allocation ×
weight) + (Ammo Allocation × weight) + (Money Allocation × weight) +
Army Size Factor + Morale Factor + Random Modifiers

------------------------------------------------------------------------

## 6. Outcomes

-   Major Victory: High morale gain, territory gain
-   Minor Victory: Moderate gains
-   Draw: Minimal change
-   Minor Defeat: Moderate losses
-   Major Defeat: Heavy losses

------------------------------------------------------------------------

## 7. Territory Control

Regions are tracked as: - Union-controlled - Confederacy-controlled -
Contested

------------------------------------------------------------------------

## 8. AI Design

The AI: - Uses weighted random allocation - Slightly adapts each turn

------------------------------------------------------------------------

## 9. Victory Conditions

Final score is based on: - Victory Points - Morale - Remaining troops -
Territory controlled

------------------------------------------------------------------------

## 10. Technical Notes

-   Python 3
-   tkinter GUI
-   Single-file app

------------------------------------------------------------------------

# Part 2: User Guide

## Getting Started

Run: python civil_war_gui.py

------------------------------------------------------------------------

## Objective

Win the campaign by outperforming the opposing side.

------------------------------------------------------------------------

## Turn Allocation

Each turn distribute:

Troops + Food + Ammo + Money = 100%

------------------------------------------------------------------------

## Strategy Tips

-   Troops = power
-   Food = sustainability
-   Ammo = combat effectiveness
-   Money = long-term support

------------------------------------------------------------------------

## Map

-   Blue = Union
-   Red = Confederacy
-   Gold = Contested

------------------------------------------------------------------------

## Winning

Highest score at end of campaign wins.

------------------------------------------------------------------------

## Controls

-   Adjust sliders
-   Commit Turn
-   New Game

------------------------------------------------------------------------

Enjoy commanding your army!
