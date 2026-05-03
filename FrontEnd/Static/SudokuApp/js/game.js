'use strict'

function MarkChangeableCells()
{
    for (var i = 0; i < 9; i++)
    {
        for (let j = 0; j < 9; j++)
        {
            let cell = document.getElementById(`${i.toString()}${j.toString()}`);
            let existClassChangeableCell = false;
            cell.classList.forEach(item => { if (item == "changeable_cell") existClassChangeableCell = true; });
            if (cell.innerHTML == " " && !existClassChangeableCell) cell.classList.add("changeable_cell");
        }
    }
}



function FillGameMove(row, column, value)
{
    let cell = document.getElementById(`${row.toString()}${column.toString()}`);
    cell.innerHTML = value.toString();
    let existClassUserCell = false;
    cell.classList.forEach(element => { if (element == "user_cell") existClassUserCell = true; });
    if (!existClassUserCell) cell.classList.add("user_cell");
}



function CellClick(element)
{
    for (let i = 0; i < 9; i++)
    {
        for (let j = 0; j < 9; j++)
        {
            let cell = document.getElementById(`${i.toString()}${j.toString()}`);
            cell.style.background = "transparent";
            cell.classList.remove("choised_cell");
        }
    }

    let existClassChangeableCell = false;
    element.classList.forEach(item => { if (item == "changeable_cell") existClassChangeableCell = true; });
    if (existClassChangeableCell) element.style.background = "#4c5300";

    let existClassChoisedCell = false;
    element.classList.forEach(item => { if (item == "choised_cell") existClassChoisedCell = true; });
    if (existClassChangeableCell && !existClassChoisedCell) element.classList.add("choised_cell");
}



function ChangeDigit(digit, link)
{
    try
    {
        let choised_cell = document.getElementsByClassName("choised_cell");
        if (choised_cell.length == 0) throw new Error("Не выбрана ячейка");
        if (choised_cell.length != 1) throw new Error("Ошибка выбора ячейки");
        let row = choised_cell[0].id[0];
        let column = choised_cell[0].id[1];
        window.open(`${link}?row=${row}&column=${column}&value=${digit}`, "_self");
    }
    
    catch (ex)
    {
        alert(`Ошибка: ${ex}`);
        return;
    }
}



function MarkIncorrectCell(id_cell)
{
   let cell = document.getElementById(id_cell);
   cell.style.background = "#530000";
}



