- Implement common interface for all cyphers:
  - **Support 3 modes**: standard mode, file mode, interactive mode
  - **Standard:** read input from stdin, write output to stdout (no flags)
  - **File mode:** Flag `-f INPUTFILE`, standard outputfile (`INPUTFILE_out.EXT`), flag
    `-o OUTPUTFILE` for custom outputfile (both flags take `/path/to/file`)
  - **Interacitve mode:** Flag `-i`, prompt for input, print output to screen, flag
    `-o OUTPUTFILE` to write output to file, flag `--stdout` to write output to
    STDOUT
- Implement modes for decrypt/encrypt `-m d|e`
