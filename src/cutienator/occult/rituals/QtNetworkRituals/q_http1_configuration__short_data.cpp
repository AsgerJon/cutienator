//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhttp1configuration.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/qhttp1configuration.h>

//  QHttp1Configuration::ShortData::ShortData()
extern "C" Q_DECL_EXPORT
QHttp1Configuration::ShortData *ritual_ZN19QHttp1Configuration9ShortDataC1Ev() {
  return new QHttp1Configuration::ShortData();
}

//  reads the data member std::uint8_t
//      QHttp1Configuration::ShortData::numConnectionsPerHost
extern "C" Q_DECL_EXPORT
std::uint8_t ritual_get_19QHttp1Configuration9ShortData21numConnectionsPerHost(
    QHttp1Configuration::ShortData *self) {
  return self->numConnectionsPerHost;
}

//  writes the data member std::uint8_t
//      QHttp1Configuration::ShortData::numConnectionsPerHost
extern "C" Q_DECL_EXPORT
void ritual_set_19QHttp1Configuration9ShortData21numConnectionsPerHost(
    QHttp1Configuration::ShortData *self,
    std::uint8_t value) {
  self->numConnectionsPerHost = value;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
