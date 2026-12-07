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

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  QHttp1Configuration::ShortData::~ShortData()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHttp1Configuration9ShortDataD1Ev(
    QHttp1Configuration::ShortData *self) {
  delete self;
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  the QMetaType of QHttp1Configuration::ShortData, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttp1Configuration_ShortData() {
  return new QMetaType(QMetaType::fromType<QHttp1Configuration::ShortData>());
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
