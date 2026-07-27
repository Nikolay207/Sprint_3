class OnlineSalesRegisterCollector:

    def init(self):
        self.__name_items = []
        self.__number_items = 0
        self.__item_price = {'чипсы': 50, 'кола': 100, 'печенье': 45, 'молоко': 55, 'кефир': 70}
        self.__tax_rate = {'чипсы': 20, 'кола': 20, 'печенье': 20, 'молоко': 10, 'кефир': 10}

    @property
    def name_items(self):
        return  self.__name_items

    @property
    def number_items(self):
        return self.__number_items

    def add_item_to_cheque (self,name):
        if len(name) == 0 or len(name) >40:
            raise ValueError ('Нельзя добавить товар, если в его названии нет символов или их больше 40')
        if name not in self.__item_price:
            raise NameError('Позиция отсутствует в товарном справочнике')
        else:
            self.__number_items += 1
            self.__name_items.append(name)

    def delete_item_from_check (self,name):
        if name not in self.__name_items:
            raise NameError ('Позиция отсутствует в чеке')
        else:
            self.__name_items.remove(name)
            self.__number_items -= 1

    def check_amount(self):
        total = []
        for key in self.__name_items:
            if key in self.__item_price:
                total.append(self.__item_price[key])
        sum = 0
        for i in total:
            sum += i
        if self.__number_items > 10:
            return sum * 0.9
        else:
            return sum

    def twenty_percent_tax_calculation(self):
        twenty_percent_tax = []
        total = []
        sum = 0
        for key in self.__name_items:
            if self.__tax_rate.get(key) == 20:
                twenty_percent_tax.append(key)
        for i in twenty_percent_tax:
            total.append(self.__item_price[i])
        for d in total:
            sum += d
        if self.__number_items > 10:
            sum *= 0.9
        return sum * 0.2

    def ten_percent_tax_calculation(self):
        ten_percent_tax = []
        total = []
        sum = 0
        for key in self.__name_items:
            if self.__tax_rate.get(key) == 10:
                ten_percent_tax.append(key)
        for i in ten_percent_tax:
            total.append(self.__item_price[i])
        for d in total:
            sum += d
        if self.__number_items > 10:
            sum *= 0.9
        return sum * 0.1

    def total_tax(self):
        result = self.ten_percent_tax_calculation() + self.twenty_percent_tax_calculation()
        return result

    @staticmethod
    def get_telephone_number(telephone_number):
        if type(telephone_number) != int:
           raise ValueError ('Необходимо ввести цифры')
        if len(str(telephone_number)) != 10:  # по ТЗ проверка только чтобы цифр было не больше 10, что должно быть если их меньше - не написано, мне кажется правильнее с !=
            raise  ValueError ('Необходимо ввести 10 цифр после "+7"')
        else:
            return f'+7{telephone_number}'