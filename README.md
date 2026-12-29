[28.12.26]

Type: Its NOT module for Python or Any, its code-template,
and full idea realization for your projects
-
Part 1:
What is it S-API?
-

S-API(or SAPI)v2 its easy protocol for your projects, control, send state, or any.

how it see?
lets look example:

1 c RED b 70

looks different for read
and this

1 - (0 index) its power, 0 or 1 (on or off), but it main param.
others, not main, its optional.

c - color. 

b - brightness

Part 2:
Why you simply not use JSON or any?
-

__Because latency in lamp, or motor important than read.__

easy for delivery, size less than JSON

and latency( ms ) go down, because program use all bytes. 
JSON better for reading, but size, biggest than S-APIv2.
why?

in data you have { } , : ", ' and any.

also, you need write data-parser, using big and slow modules, when you NEED MORE speed.

-
Part 3:
How i can upgrade S-APIv2?
-

You can send your ideas into issues, with issue type "Idea".
also, you can write bugs, i try to fix it.




