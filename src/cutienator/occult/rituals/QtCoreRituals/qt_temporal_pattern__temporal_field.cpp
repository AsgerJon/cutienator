//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qttemporalpattern_p.h, Qt 6.12.0. Changes
//  made here are lost.
#include <QtCore/qglobal.h>
#include <QtCore/private/qglobal_p.h>
#if QT_CONFIG(datestring)
#if QT_CONFIG(datestring)
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qttemporalpattern_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  DateTimePart QtTemporalPattern::TemporalField::part() const
extern "C" Q_DECL_EXPORT
QtTemporalPattern::DateTimePart ritual_ZNK17QtTemporalPattern13TemporalField4partEv(
    const QtTemporalPattern::TemporalField *self) {
  return self->part();
}

//  bool operator==(const TemporalField &lhs, const TemporalField &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtTemporalPatterneqERKNS_13TemporalFieldES2_(
    const QtTemporalPattern::TemporalField *lhs,
    const QtTemporalPattern::TemporalField *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const TemporalField &lhs, const TemporalField &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN17QtTemporalPatternneERKNS_13TemporalFieldES2_(
    const QtTemporalPattern::TemporalField *lhs,
    const QtTemporalPattern::TemporalField *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QtTemporalPattern::TemporalField::~TemporalField()
extern "C" Q_DECL_EXPORT
void ritual_ZN17QtTemporalPattern13TemporalFieldD1Ev(
    QtTemporalPattern::TemporalField *self) {
  delete self;
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(datestring)
#if QT_CONFIG(datestring)
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>

//  QtTemporalPattern::TemporalField::TemporalField()
extern "C" Q_DECL_EXPORT
QtTemporalPattern::TemporalField *ritual_ZN17QtTemporalPattern13TemporalFieldC1Ev() {
  return new QtTemporalPattern::TemporalField();
}

//  QtTemporalPattern::TemporalField::TemporalField(const
//      QtTemporalPattern::TemporalField &other)
extern "C" Q_DECL_EXPORT
QtTemporalPattern::TemporalField *ritual_ZN17QtTemporalPattern13TemporalFieldC1ERKS0_(
    const QtTemporalPattern::TemporalField *other) {
  return new QtTemporalPattern::TemporalField(*other);
}

//  reads the data member QString QtTemporalPattern::TemporalField::literal
extern "C" Q_DECL_EXPORT
QString *ritual_get_17QtTemporalPattern13TemporalField7literal(
    QtTemporalPattern::TemporalField *self) {
  return new QString(self->literal);
}

//  writes the data member QString QtTemporalPattern::TemporalField::literal
extern "C" Q_DECL_EXPORT
void ritual_set_17QtTemporalPattern13TemporalField7literal(
    QtTemporalPattern::TemporalField *self,
    const QString *value) {
  self->literal = *value;
}

//  reads the data member qsizetype QtTemporalPattern::TemporalField::width
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_17QtTemporalPattern13TemporalField5width(
    QtTemporalPattern::TemporalField *self) {
  return self->width;
}

//  writes the data member qsizetype QtTemporalPattern::TemporalField::width
extern "C" Q_DECL_EXPORT
void ritual_set_17QtTemporalPattern13TemporalField5width(
    QtTemporalPattern::TemporalField *self,
    qsizetype value) {
  self->width = value;
}

//  reads the data member TemporalFieldFlags
//      QtTemporalPattern::TemporalField::options
extern "C" Q_DECL_EXPORT
int ritual_get_17QtTemporalPattern13TemporalField7options(
    QtTemporalPattern::TemporalField *self) {
  return static_cast<int>(self->options.toInt());
}

//  writes the data member TemporalFieldFlags
//      QtTemporalPattern::TemporalField::options
extern "C" Q_DECL_EXPORT
void ritual_set_17QtTemporalPattern13TemporalField7options(
    QtTemporalPattern::TemporalField *self,
    int value) {
  self->options = QFlags<QtTemporalPattern::TemporalFieldFlag>::fromInt(value);
}

//  reads the data member TemporalFieldCategory
//      QtTemporalPattern::TemporalField::category
extern "C" Q_DECL_EXPORT
QtTemporalPattern::TemporalFieldCategory ritual_get_17QtTemporalPattern13TemporalField8category(
    QtTemporalPattern::TemporalField *self) {
  return self->category;
}

//  writes the data member TemporalFieldCategory
//      QtTemporalPattern::TemporalField::category
extern "C" Q_DECL_EXPORT
void ritual_set_17QtTemporalPattern13TemporalField8category(
    QtTemporalPattern::TemporalField *self,
    QtTemporalPattern::TemporalFieldCategory value) {
  self->category = value;
}

//  QList<QtTemporalPattern::TemporalField>::QList()
extern "C" Q_DECL_EXPORT
QList<QtTemporalPattern::TemporalField> *ritual_list_make_QtTemporalPattern__TemporalField() {
  return new QList<QtTemporalPattern::TemporalField>();
}

//  void QList<QtTemporalPattern::TemporalField>::append(const
//      QtTemporalPattern::TemporalField &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QtTemporalPattern__TemporalField(
    QList<QtTemporalPattern::TemporalField> *self,
    const QtTemporalPattern::TemporalField *element) {
  self->append(*element);
}

//  qsizetype QList<QtTemporalPattern::TemporalField>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QtTemporalPattern__TemporalField(
    const QList<QtTemporalPattern::TemporalField> *self) {
  return self->size();
}

//  const QtTemporalPattern::TemporalField
//      &QList<QtTemporalPattern::TemporalField>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QtTemporalPattern::TemporalField *ritual_list_at_QtTemporalPattern__TemporalField(
    const QList<QtTemporalPattern::TemporalField> *self,
    long long index) {
  return new QtTemporalPattern::TemporalField(self->at(index));
}

//  QList<QtTemporalPattern::TemporalField>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QtTemporalPattern__TemporalField(
    QList<QtTemporalPattern::TemporalField> *self) {
  delete self;
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(datestring)
#if QT_CONFIG(datestring)

//  the QMetaType of QtTemporalPattern::TemporalField, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QtTemporalPattern_TemporalField() {
  return new QMetaType(QMetaType::fromType<QtTemporalPattern::TemporalField>());
}

//  the QMetaType of QList<QtTemporalPattern::TemporalField>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QtTemporalPattern__TemporalField() {
  return new QMetaType(QMetaType::fromType<QList<QtTemporalPattern::TemporalField>>());
}

//  the QMetaSequence of QList<QtTemporalPattern::TemporalField>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QtTemporalPattern__TemporalField() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QtTemporalPattern::TemporalField>>());
}

#endif  // QT_CONFIG(datestring)
#endif  // QT_CONFIG(datestring)
