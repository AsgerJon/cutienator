//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qhttp1configuration.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(http)
#if QT_CONFIG(http)
#include <QtNetwork/qhttp1configuration.h>

//  QHttp1Configuration::QHttp1Configuration()
extern "C" Q_DECL_EXPORT
QHttp1Configuration *ritual_ZN19QHttp1ConfigurationC1Ev() {
  return new QHttp1Configuration();
}

//  QHttp1Configuration::QHttp1Configuration(const QHttp1Configuration
//      &other)
extern "C" Q_DECL_EXPORT
QHttp1Configuration *ritual_ZN19QHttp1ConfigurationC1ERKS_(
    const QHttp1Configuration *other) {
  return new QHttp1Configuration(*other);
}

//  QHttp1Configuration::QHttp1Configuration(QHttp1Configuration &&other)
extern "C" Q_DECL_EXPORT
QHttp1Configuration *ritual_ZN19QHttp1ConfigurationC1EOS_(
    QHttp1Configuration *other) {
  return new QHttp1Configuration(std::move(*other));
}

//  QHttp1Configuration &QHttp1Configuration::operator=(const
//      QHttp1Configuration &other)
extern "C" Q_DECL_EXPORT
QHttp1Configuration *ritual_ZN19QHttp1ConfigurationaSERKS_(
    QHttp1Configuration *self,
    const QHttp1Configuration *other) {
  return &(self->operator=(*other));
}

//  QHttp1Configuration &QHttp1Configuration::operator=(QHttp1Configuration
//      &&other)
extern "C" Q_DECL_EXPORT
QHttp1Configuration *ritual_ZN19QHttp1ConfigurationaSEOS_(
    QHttp1Configuration *self,
    QHttp1Configuration *other) {
  return &(self->operator=(std::move(*other)));
}

//  QHttp1Configuration::~QHttp1Configuration()
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHttp1ConfigurationD1Ev(QHttp1Configuration *self) {
  delete self;
}

//  void QHttp1Configuration::setNumberOfConnectionsPerHost(qsizetype amount)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHttp1Configuration29setNumberOfConnectionsPerHostEx(
    QHttp1Configuration *self,
    qsizetype amount) {
  self->setNumberOfConnectionsPerHost(amount);
}

//  qsizetype QHttp1Configuration::numberOfConnectionsPerHost() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK19QHttp1Configuration26numberOfConnectionsPerHostEv(
    const QHttp1Configuration *self) {
  return self->numberOfConnectionsPerHost();
}

//  void QHttp1Configuration::swap(QHttp1Configuration &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN19QHttp1Configuration4swapERS_(
    QHttp1Configuration *self,
    QHttp1Configuration *other) {
  self->swap(*other);
}

//  bool QHttp1Configuration::equals(const QHttp1Configuration &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK19QHttp1Configuration6equalsERKS_(
    const QHttp1Configuration *self,
    const QHttp1Configuration *other) {
  return self->equals(*other);
}

//  size_t QHttp1Configuration::hash(size_t seed) const
extern "C" Q_DECL_EXPORT
size_t ritual_ZNK19QHttp1Configuration4hashEm(
    const QHttp1Configuration *self,
    size_t seed) {
  return self->hash(seed);
}

//  bool operator==(const QHttp1Configuration &lhs, const QHttp1Configuration
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK19QHttp1ConfigurationS1_(
    const QHttp1Configuration *lhs,
    const QHttp1Configuration *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QHttp1Configuration &lhs, const QHttp1Configuration
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK19QHttp1ConfigurationS1_(
    const QHttp1Configuration *lhs,
    const QHttp1Configuration *rhs) {
  return operator!=(*lhs, *rhs);
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(http)
#if QT_CONFIG(http)

//  the QMetaType of QHttp1Configuration, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QHttp1Configuration() {
  return new QMetaType(QMetaType::fromType<QHttp1Configuration>());
}

#endif  // QT_CONFIG(http)
#endif  // QT_CONFIG(http)
