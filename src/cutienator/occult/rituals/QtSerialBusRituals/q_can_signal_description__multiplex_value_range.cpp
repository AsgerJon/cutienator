//  Written by dev_tooling.RitualGenerator from the records of
//  QtSerialBus/qcansignaldescription.h, Qt 6.12.0. Changes made here are
//  lost.
#include <QtSerialBus/qcansignaldescription.h>
#include <QtCore/qdebug.h>

//  bool operator==(const MultiplexValueRange &lhs, const MultiplexValueRange
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRKN21QCanSignalDescription19MultiplexValueRangeES2_(
    const QCanSignalDescription::MultiplexValueRange *lhs,
    const QCanSignalDescription::MultiplexValueRange *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const MultiplexValueRange &lhs, const MultiplexValueRange
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRKN21QCanSignalDescription19MultiplexValueRangeES2_(
    const QCanSignalDescription::MultiplexValueRange *lhs,
    const QCanSignalDescription::MultiplexValueRange *rhs) {
  return operator!=(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug dbg, const MultiplexValueRange &range)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRKN21QCanSignalDescription19MultiplexValueRangeE(
    const QDebug *dbg,
    const QCanSignalDescription::MultiplexValueRange *range) {
  return new QDebug(operator<<(*dbg, *range));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug QCanSignalDescription::MultiplexValueRange::debugStreaming(QDebug
//      dbg, const MultiplexValueRange &range)
extern "C" Q_DECL_EXPORT
QDebug *ritual_ZN21QCanSignalDescription19MultiplexValueRange14debugStreamingE6QDebugRKS0_(
    const QDebug *dbg,
    const QCanSignalDescription::MultiplexValueRange *range) {
  return new QDebug(
      QCanSignalDescription::MultiplexValueRange::debugStreaming(
          *dbg,
          *range));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QCanSignalDescription::MultiplexValueRange::~MultiplexValueRange()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QCanSignalDescription19MultiplexValueRangeD1Ev(
    QCanSignalDescription::MultiplexValueRange *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QCanSignalDescription::MultiplexValueRange::MultiplexValueRange()
extern "C" Q_DECL_EXPORT
QCanSignalDescription::MultiplexValueRange *ritual_ZN21QCanSignalDescription19MultiplexValueRangeC1Ev() {
  return new QCanSignalDescription::MultiplexValueRange();
}

//  QCanSignalDescription::MultiplexValueRange::MultiplexValueRange(const
//      QCanSignalDescription::MultiplexValueRange &other)
extern "C" Q_DECL_EXPORT
QCanSignalDescription::MultiplexValueRange *ritual_ZN21QCanSignalDescription19MultiplexValueRangeC1ERKS0_(
    const QCanSignalDescription::MultiplexValueRange *other) {
  return new QCanSignalDescription::MultiplexValueRange(*other);
}

//  reads the data member QVariant
//      QCanSignalDescription::MultiplexValueRange::minimum
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_21QCanSignalDescription19MultiplexValueRange7minimum(
    QCanSignalDescription::MultiplexValueRange *self) {
  return &self->minimum;
}

//  writes the data member QVariant
//      QCanSignalDescription::MultiplexValueRange::minimum
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanSignalDescription19MultiplexValueRange7minimum(
    QCanSignalDescription::MultiplexValueRange *self,
    const QVariant *value) {
  self->minimum = *value;
}

//  reads the data member QVariant
//      QCanSignalDescription::MultiplexValueRange::maximum
extern "C" Q_DECL_EXPORT
QVariant *ritual_get_21QCanSignalDescription19MultiplexValueRange7maximum(
    QCanSignalDescription::MultiplexValueRange *self) {
  return &self->maximum;
}

//  writes the data member QVariant
//      QCanSignalDescription::MultiplexValueRange::maximum
extern "C" Q_DECL_EXPORT
void ritual_set_21QCanSignalDescription19MultiplexValueRange7maximum(
    QCanSignalDescription::MultiplexValueRange *self,
    const QVariant *value) {
  self->maximum = *value;
}

//  QList<QCanSignalDescription::MultiplexValueRange>::QList()
extern "C" Q_DECL_EXPORT
QList<QCanSignalDescription::MultiplexValueRange> *ritual_list_make_QCanSignalDescription__MultiplexValueRange() {
  return new QList<QCanSignalDescription::MultiplexValueRange>();
}

//  void QList<QCanSignalDescription::MultiplexValueRange>::append(const
//      QCanSignalDescription::MultiplexValueRange &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCanSignalDescription__MultiplexValueRange(
    QList<QCanSignalDescription::MultiplexValueRange> *self,
    const QCanSignalDescription::MultiplexValueRange *element) {
  self->append(*element);
}

//  qsizetype QList<QCanSignalDescription::MultiplexValueRange>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCanSignalDescription__MultiplexValueRange(
    const QList<QCanSignalDescription::MultiplexValueRange> *self) {
  return self->size();
}

//  const QCanSignalDescription::MultiplexValueRange
//      &QList<QCanSignalDescription::MultiplexValueRange>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QCanSignalDescription::MultiplexValueRange *ritual_list_at_QCanSignalDescription__MultiplexValueRange(
    const QList<QCanSignalDescription::MultiplexValueRange> *self,
    long long index) {
  return new QCanSignalDescription::MultiplexValueRange(self->at(index));
}

//  QList<QCanSignalDescription::MultiplexValueRange>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCanSignalDescription__MultiplexValueRange(
    QList<QCanSignalDescription::MultiplexValueRange> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCanSignalDescription::MultiplexValueRange, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCanSignalDescription_MultiplexValueRange() {
  return new QMetaType(QMetaType::fromType<QCanSignalDescription::MultiplexValueRange>());
}

//  the QMetaType of QList<QCanSignalDescription::MultiplexValueRange>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCanSignalDescription__MultiplexValueRange() {
  return new QMetaType(QMetaType::fromType<QList<QCanSignalDescription::MultiplexValueRange>>());
}

//  the QMetaSequence of QList<QCanSignalDescription::MultiplexValueRange>,
//      as QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCanSignalDescription__MultiplexValueRange() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCanSignalDescription::MultiplexValueRange>>());
}
