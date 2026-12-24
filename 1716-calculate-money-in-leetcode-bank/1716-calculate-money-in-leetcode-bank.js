var totalMoney = function(n) {
    const weeks = Math.floor(n / 7);
    const days = n % 7;
    
    const fullWeeksTotal = (weeks * (2 * 28 + (weeks - 1) * 7)) / 2;
    const firstDayOfLastWeek = weeks + 1;
    const remainingDaysTotal = (days * (2 * firstDayOfLastWeek + (days - 1))) / 2;
    
    return fullWeeksTotal + remainingDaysTotal;
};
