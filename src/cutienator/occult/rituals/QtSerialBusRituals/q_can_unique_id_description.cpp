//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcanuniqueiddescription.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtSerialBus/qcanuniqueiddescription.h>

//  QCanUniqueIdDescription::QCanUniqueIdDescription()
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescription *ritual_ZN23QCanUniqueIdDescriptionC1Ev() {
  return new QCanUniqueIdDescription();
}

//  QCanUniqueIdDescription::QCanUniqueIdDescription(const
//      QCanUniqueIdDescription &other)
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescription *ritual_ZN23QCanUniqueIdDescriptionC1ERKS_(
    const QCanUniqueIdDescription *other) {
  return new QCanUniqueIdDescription(*other);
}

//  QCanUniqueIdDescription::QCanUniqueIdDescription(QCanUniqueIdDescription
//      &&other)
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescription *ritual_ZN23QCanUniqueIdDescriptionC1EOS_(
    QCanUniqueIdDescription *other) {
  return new QCanUniqueIdDescription(std::move(*other));
}

//  QCanUniqueIdDescription::~QCanUniqueIdDescription()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCanUniqueIdDescriptionD1Ev(QCanUniqueIdDescription *self) {
  delete self;
}

//  QCanUniqueIdDescription &QCanUniqueIdDescription::operator=(const
//      QCanUniqueIdDescription &other)
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescription *ritual_ZN23QCanUniqueIdDescriptionaSERKS_(
    QCanUniqueIdDescription *self,
    const QCanUniqueIdDescription *other) {
  return &(self->operator=(*other));
}

//  QCanUniqueIdDescription
//      &QCanUniqueIdDescription::operator=(QCanUniqueIdDescription &&other)
extern "C" Q_DECL_EXPORT
QCanUniqueIdDescription *ritual_ZN23QCanUniqueIdDescriptionaSEOS_(
    QCanUniqueIdDescription *self,
    QCanUniqueIdDescription *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QCanUniqueIdDescription::swap(QCanUniqueIdDescription &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCanUniqueIdDescription4swapERS_(
    QCanUniqueIdDescription *self,
    QCanUniqueIdDescription *other) {
  self->swap(*other);
}

//  bool QCanUniqueIdDescription::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QCanUniqueIdDescription7isValidEv(
    const QCanUniqueIdDescription *self) {
  return self->isValid();
}

//  QtCanBus::DataSource QCanUniqueIdDescription::source() const
extern "C" Q_DECL_EXPORT
QtCanBus::DataSource ritual_ZNK23QCanUniqueIdDescription6sourceEv(
    const QCanUniqueIdDescription *self) {
  return self->source();
}

//  void QCanUniqueIdDescription::setSource(QtCanBus::DataSource source)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCanUniqueIdDescription9setSourceEN8QtCanBus10DataSourceE(
    QCanUniqueIdDescription *self,
    QtCanBus::DataSource source) {
  self->setSource(source);
}

//  quint16 QCanUniqueIdDescription::startBit() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK23QCanUniqueIdDescription8startBitEv(
    const QCanUniqueIdDescription *self) {
  return self->startBit();
}

//  void QCanUniqueIdDescription::setStartBit(quint16 bit)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCanUniqueIdDescription11setStartBitEt(
    QCanUniqueIdDescription *self,
    quint16 bit) {
  self->setStartBit(bit);
}

//  quint8 QCanUniqueIdDescription::bitLength() const
extern "C" Q_DECL_EXPORT
quint8 ritual_ZNK23QCanUniqueIdDescription9bitLengthEv(
    const QCanUniqueIdDescription *self) {
  return self->bitLength();
}

//  void QCanUniqueIdDescription::setBitLength(quint8 length)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCanUniqueIdDescription12setBitLengthEh(
    QCanUniqueIdDescription *self,
    quint8 length) {
  self->setBitLength(length);
}

//  QSysInfo::Endian QCanUniqueIdDescription::endian() const
extern "C" Q_DECL_EXPORT
QSysInfo::Endian ritual_ZNK23QCanUniqueIdDescription6endianEv(
    const QCanUniqueIdDescription *self) {
  return self->endian();
}

//  void QCanUniqueIdDescription::setEndian(QSysInfo::Endian endian)
extern "C" Q_DECL_EXPORT
void ritual_ZN23QCanUniqueIdDescription9setEndianEN8QSysInfo6EndianE(
    QCanUniqueIdDescription *self,
    QSysInfo::Endian endian) {
  self->setEndian(endian);
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanUniqueIdDescription, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanUniqueIdDescription() {
  return new QMetaType(QMetaType::fromType<QCanUniqueIdDescription>());
}
