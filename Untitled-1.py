
import mathplotlib.plt as plt
import pandas as pd
def main():
    pass


if __name__ == 'main()' :
    main()
def main():
    weather_changes = pd.Dataframe({
        'дата': ['14 мая','15 мая','17 мая','18 мая',]
        'день': [u'13\N[DEGREE SIGN]', u'18\N[DEGREE SIGN]', u'16\N[DEGREE SIGN]', u'42\N[DEGREE SIGN]',]
        'ночь': [u'10\N[DEGREE SIGN]', u'17\N[DEGREE SIGN]', u'15\N[DEGREE SIGN]', u'-10\N[DEGREE SIGN]',]
    })
    print(weather_changes)


    plt.plot(weather_changes['день'], weather_changes['ночь'])
    plt.show()
main()