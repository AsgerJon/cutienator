//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhttp1configuration.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/qhttp1configuration.h>
#include <QtNetwork/QHttp1Configuration>

//  QHttp1Configuration::U::U(ShortData _data)
extern "C" Q_DECL_EXPORT
QHttp1Configuration::U *ritual_ZN19QHttp1Configuration1UC1ENS_9ShortDataE(
    const QHttp1Configuration::ShortData *_data) {
  return new QHttp1Configuration::U(*_data);
}

//  reads the data member QHttp1ConfigurationPrivate *
//      QHttp1Configuration::U::d
extern "C" Q_DECL_EXPORT
QHttp1ConfigurationPrivate *ritual_get_19QHttp1Configuration1U1d(
    QHttp1Configuration::U *self) {
  return self->d;
}

//  writes the data member QHttp1ConfigurationPrivate *
//      QHttp1Configuration::U::d
extern "C" Q_DECL_EXPORT
void ritual_set_19QHttp1Configuration1U1d(
    QHttp1Configuration::U *self,
    QHttp1ConfigurationPrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
