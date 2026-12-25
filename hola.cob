       IDENTIFICATION DIVISION.
       PROGRAM-ID. HOLA.
       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01 WS-CONTADOR PIC 9 VALUE 0.
       PROCEDURE DIVISION.
           DISPLAY "Hola desde GnuCOBOL - NovaCode".
           PERFORM VARYING WS-CONTADOR FROM 1 BY 1
               UNTIL WS-CONTADOR > 3
               DISPLAY "Practica " WS-CONTADOR " de 3"
           END-PERFORM.
           STOP RUN.
