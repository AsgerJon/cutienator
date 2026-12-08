//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/6.12.0/QtNetwork/private/qtcpkeepaliveconfiguration_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#include <QtNetwork/private/qtnetworkglobal_p.h>
#if QT_CONFIG(http)
#include <QtNetwork/private/qtnetworkglobal_p.h>
#include <QtNetwork/QtNetwork>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtNetwork/private/qtcpkeepaliveconfiguration_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QTcpKeepAliveConfiguration::isEqual(const QTcpKeepAliveConfiguration
//      &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK26QTcpKeepAliveConfiguration7isEqualERKS_(
    const QTcpKeepAliveConfiguration *self,
    const QTcpKeepAliveConfiguration *other) {
  return self->isEqual(*other);
}

//  bool operator==(const QTcpKeepAliveConfiguration &lhs, const
//      QTcpKeepAliveConfiguration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK26QTcpKeepAliveConfigurationS1_(
    const QTcpKeepAliveConfiguration *lhs,
    const QTcpKeepAliveConfiguration *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QTcpKeepAliveConfiguration &lhs, const
//      QTcpKeepAliveConfiguration &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK26QTcpKeepAliveConfigurationS1_(
    const QTcpKeepAliveConfiguration *lhs,
    const QTcpKeepAliveConfiguration *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QTcpKeepAliveConfiguration::~QTcpKeepAliveConfiguration()
extern "C" Q_DECL_EXPORT
void ritual_ZN26QTcpKeepAliveConfigurationD1Ev(
    QTcpKeepAliveConfiguration *self) {
  delete self;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(http)

//  QTcpKeepAliveConfiguration::QTcpKeepAliveConfiguration()
extern "C" Q_DECL_EXPORT
QTcpKeepAliveConfiguration *ritual_ZN26QTcpKeepAliveConfigurationC1Ev() {
  return new QTcpKeepAliveConfiguration();
}

//  QTcpKeepAliveConfiguration::QTcpKeepAliveConfiguration(const
//      QTcpKeepAliveConfiguration &other)
extern "C" Q_DECL_EXPORT
QTcpKeepAliveConfiguration *ritual_ZN26QTcpKeepAliveConfigurationC1ERKS_(
    const QTcpKeepAliveConfiguration *other) {
  return new QTcpKeepAliveConfiguration(*other);
}

//  reads the data member std::chrono::duration<int>
//      QTcpKeepAliveConfiguration::idleTimeBeforeProbes
extern "C" Q_DECL_EXPORT
long long ritual_get_26QTcpKeepAliveConfiguration20idleTimeBeforeProbes(
    QTcpKeepAliveConfiguration *self) {
  return static_cast<long long>(self->idleTimeBeforeProbes.count());
}

//  writes the data member std::chrono::duration<int>
//      QTcpKeepAliveConfiguration::idleTimeBeforeProbes
extern "C" Q_DECL_EXPORT
void ritual_set_26QTcpKeepAliveConfiguration20idleTimeBeforeProbes(
    QTcpKeepAliveConfiguration *self,
    long long value) {
  self->idleTimeBeforeProbes = std::chrono::duration<int>(value);
}

//  reads the data member std::chrono::duration<int>
//      QTcpKeepAliveConfiguration::intervalBetweenProbes
extern "C" Q_DECL_EXPORT
long long ritual_get_26QTcpKeepAliveConfiguration21intervalBetweenProbes(
    QTcpKeepAliveConfiguration *self) {
  return static_cast<long long>(self->intervalBetweenProbes.count());
}

//  writes the data member std::chrono::duration<int>
//      QTcpKeepAliveConfiguration::intervalBetweenProbes
extern "C" Q_DECL_EXPORT
void ritual_set_26QTcpKeepAliveConfiguration21intervalBetweenProbes(
    QTcpKeepAliveConfiguration *self,
    long long value) {
  self->intervalBetweenProbes = std::chrono::duration<int>(value);
}

//  reads the data member int QTcpKeepAliveConfiguration::probeCount
extern "C" Q_DECL_EXPORT
int ritual_get_26QTcpKeepAliveConfiguration10probeCount(
    QTcpKeepAliveConfiguration *self) {
  return self->probeCount;
}

//  writes the data member int QTcpKeepAliveConfiguration::probeCount
extern "C" Q_DECL_EXPORT
void ritual_set_26QTcpKeepAliveConfiguration10probeCount(
    QTcpKeepAliveConfiguration *self,
    int value) {
  self->probeCount = value;
}

#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)

//  the QMetaType of QTcpKeepAliveConfiguration, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTcpKeepAliveConfiguration() {
  return new QMetaType(QMetaType::fromType<QTcpKeepAliveConfiguration>());
}

#endif  // QT_CONFIG(http)
