# Optimization engine

This module is reserved for the OR-Tools constraint optimization engine.

Hard constraints should include:
- no room double-booking
- no lecturer double-booking
- no student/cohort double-booking
- room capacity
- room/session compatibility
- lecturer availability
- required duration

Soft constraints may include:
- preferred lecturer times
- balanced daily workload
- reduced gaps
- preferred rooms
- reduced late/early sessions

The solver should return a timetable plus diagnostics and an optimization score.
