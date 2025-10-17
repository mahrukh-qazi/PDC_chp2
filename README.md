
Hey there! 

This repo is a collection of five simple Python scripts, each showing a different way that threads or processes can work together (or not…) on the same big task: calculating squares of numbers up to a million.

Here’s what these files show:

Some just run threads, no rules.

Some use locks so only one thread works at a time.

Some only lock a little.

One shows what happens with a reentrant lock.

Another uses a semaphore, just to shake things up.

If you’re curious about how Python handles threads and locks—or if you want to see the difference that a lock or semaphore makes—run these scripts and watch your CPU in action.

Try them out, compare their outputs, and see which pattern makes things faster, slower, or just a little safer.


