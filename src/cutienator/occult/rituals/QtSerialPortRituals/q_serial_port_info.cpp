//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialPort/qserialportinfo.h, Qt 6.12.0. Changes made here are lost.
#include <QtSerialPort/qserialportinfo.h>
#include <QtCore/qstring.h>
#include <QtSerialPort/QtSerialPort>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtSerialPort/private/qserialportinfo_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qlist.h>
#include <QtCore/QList>

//  QSerialPortInfoPrivate *QSerialPortInfo::d_func()
extern "C" Q_DECL_EXPORT
QSerialPortInfoPrivate *ritual_ZN15QSerialPortInfo6d_funcEv(
    QSerialPortInfo *self) {
  return self->d_func();
}

//  const QSerialPortInfoPrivate *QSerialPortInfo::d_func() const
extern "C" Q_DECL_EXPORT
const QSerialPortInfoPrivate *ritual_ZNK15QSerialPortInfo6d_funcEv(
    const QSerialPortInfo *self) {
  return self->d_func();
}

//  QSerialPortInfo::QSerialPortInfo()
extern "C" Q_DECL_EXPORT
QSerialPortInfo *ritual_ZN15QSerialPortInfoC1Ev() {
  return new QSerialPortInfo();
}

//  QSerialPortInfo::QSerialPortInfo(const QSerialPort &port)
extern "C" Q_DECL_EXPORT
QSerialPortInfo *ritual_ZN15QSerialPortInfoC1ERK11QSerialPort(
    const QSerialPort *port) {
  return new QSerialPortInfo(*port);
}

//  QSerialPortInfo::QSerialPortInfo(const QString &name)
extern "C" Q_DECL_EXPORT
QSerialPortInfo *ritual_ZN15QSerialPortInfoC1ERK7QString(
    const QString *name) {
  return new QSerialPortInfo(*name);
}

//  QSerialPortInfo::QSerialPortInfo(const QSerialPortInfo &other)
extern "C" Q_DECL_EXPORT
QSerialPortInfo *ritual_ZN15QSerialPortInfoC1ERKS_(
    const QSerialPortInfo *other) {
  return new QSerialPortInfo(*other);
}

//  QSerialPortInfo::~QSerialPortInfo()
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSerialPortInfoD1Ev(QSerialPortInfo *self) {
  delete self;
}

//  QSerialPortInfo &QSerialPortInfo::operator=(const QSerialPortInfo &other)
extern "C" Q_DECL_EXPORT
QSerialPortInfo *ritual_ZN15QSerialPortInfoaSERKS_(
    QSerialPortInfo *self,
    const QSerialPortInfo *other) {
  return &(self->operator=(*other));
}

//  void QSerialPortInfo::swap(QSerialPortInfo &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN15QSerialPortInfo4swapERS_(
    QSerialPortInfo *self,
    QSerialPortInfo *other) {
  self->swap(*other);
}

//  QString QSerialPortInfo::portName() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSerialPortInfo8portNameEv(
    const QSerialPortInfo *self) {
  return new QString(self->portName());
}

//  QString QSerialPortInfo::systemLocation() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSerialPortInfo14systemLocationEv(
    const QSerialPortInfo *self) {
  return new QString(self->systemLocation());
}

//  QString QSerialPortInfo::description() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSerialPortInfo11descriptionEv(
    const QSerialPortInfo *self) {
  return new QString(self->description());
}

//  QString QSerialPortInfo::manufacturer() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSerialPortInfo12manufacturerEv(
    const QSerialPortInfo *self) {
  return new QString(self->manufacturer());
}

//  QString QSerialPortInfo::serialNumber() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK15QSerialPortInfo12serialNumberEv(
    const QSerialPortInfo *self) {
  return new QString(self->serialNumber());
}

//  quint16 QSerialPortInfo::vendorIdentifier() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK15QSerialPortInfo16vendorIdentifierEv(
    const QSerialPortInfo *self) {
  return self->vendorIdentifier();
}

//  quint16 QSerialPortInfo::productIdentifier() const
extern "C" Q_DECL_EXPORT
quint16 ritual_ZNK15QSerialPortInfo17productIdentifierEv(
    const QSerialPortInfo *self) {
  return self->productIdentifier();
}

//  bool QSerialPortInfo::hasVendorIdentifier() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSerialPortInfo19hasVendorIdentifierEv(
    const QSerialPortInfo *self) {
  return self->hasVendorIdentifier();
}

//  bool QSerialPortInfo::hasProductIdentifier() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSerialPortInfo20hasProductIdentifierEv(
    const QSerialPortInfo *self) {
  return self->hasProductIdentifier();
}

//  bool QSerialPortInfo::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK15QSerialPortInfo6isNullEv(const QSerialPortInfo *self) {
  return self->isNull();
}

//  QList<qint32> QSerialPortInfo::standardBaudRates()
extern "C" Q_DECL_EXPORT
QList<qint32> *ritual_ZN15QSerialPortInfo17standardBaudRatesEv() {
  return new QList<qint32>(QSerialPortInfo::standardBaudRates());
}

//  QList<QSerialPortInfo> QSerialPortInfo::availablePorts()
extern "C" Q_DECL_EXPORT
QList<QSerialPortInfo> *ritual_ZN15QSerialPortInfo14availablePortsEv() {
  return new QList<QSerialPortInfo>(QSerialPortInfo::availablePorts());
}

//  QSerialPortInfo::QSerialPortInfo(const QSerialPortInfoPrivate &dd)
extern "C" Q_DECL_EXPORT
QSerialPortInfo *ritual_ZN15QSerialPortInfoC1ERK22QSerialPortInfoPrivate(
    const QSerialPortInfoPrivate *dd) {
  return new QSerialPortInfo(*dd);
}

//  QList<QSerialPortInfo>::QList()
extern "C" Q_DECL_EXPORT
QList<QSerialPortInfo> *ritual_list_make_QSerialPortInfo() {
  return new QList<QSerialPortInfo>();
}

//  void QList<QSerialPortInfo>::append(const QSerialPortInfo &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSerialPortInfo(
    QList<QSerialPortInfo> *self,
    const QSerialPortInfo *element) {
  self->append(*element);
}

//  qsizetype QList<QSerialPortInfo>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSerialPortInfo(
    const QList<QSerialPortInfo> *self) {
  return self->size();
}

//  const QSerialPortInfo &QList<QSerialPortInfo>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSerialPortInfo *ritual_list_at_QSerialPortInfo(
    const QList<QSerialPortInfo> *self,
    long long index) {
  return new QSerialPortInfo(self->at(index));
}

//  QList<QSerialPortInfo>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSerialPortInfo(QList<QSerialPortInfo> *self) {
  delete self;
}

//  a QList<qint32> a ritual of QSerialPortInfo gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QSerialPortInfo__QList_qint32(QList<qint32> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSerialPortInfo, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSerialPortInfo() {
  return new QMetaType(QMetaType::fromType<QSerialPortInfo>());
}

//  the QMetaType of QList<QSerialPortInfo>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSerialPortInfo() {
  return new QMetaType(QMetaType::fromType<QList<QSerialPortInfo>>());
}

//  the QMetaSequence of QList<QSerialPortInfo>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSerialPortInfo() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSerialPortInfo>>());
}
