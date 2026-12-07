//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qtextformat.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtextformat.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QTextLength::QTextLength()
extern "C" Q_DECL_EXPORT
QTextLength *ritual_ZN11QTextLengthC1Ev() {
  return new QTextLength();
}

//  QTextLength::QTextLength(Type type, qreal value)
extern "C" Q_DECL_EXPORT
QTextLength *ritual_ZN11QTextLengthC1ENS_4TypeEd(
    QTextLength::Type type,
    qreal value) {
  return new QTextLength(type, value);
}

//  Type QTextLength::type() const
extern "C" Q_DECL_EXPORT
QTextLength::Type ritual_ZNK11QTextLength4typeEv(const QTextLength *self) {
  return self->type();
}

//  qreal QTextLength::value(qreal maximumLength) const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QTextLength5valueEd(
    const QTextLength *self,
    qreal maximumLength) {
  return self->value(maximumLength);
}

//  qreal QTextLength::rawValue() const
extern "C" Q_DECL_EXPORT
qreal ritual_ZNK11QTextLength8rawValueEv(const QTextLength *self) {
  return self->rawValue();
}

//  bool QTextLength::operator==(const QTextLength &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QTextLengtheqERKS_(
    const QTextLength *self,
    const QTextLength *other) {
  return self->operator==(*other);
}

//  bool QTextLength::operator!=(const QTextLength &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QTextLengthneERKS_(
    const QTextLength *self,
    const QTextLength *other) {
  return self->operator!=(*other);
}

//  QVariant QTextLength::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK11QTextLengthcv8QVariantEv(const QTextLength *self) {
  return new QVariant(self->operator QVariant());
}

//  QDataStream &operator<<(QDataStream &a0, const QTextLength &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK11QTextLength(
    QDataStream *a0,
    const QTextLength *a1) {
  return &(operator<<(*a0, *a1));
}

//  QDataStream &operator>>(QDataStream &a0, QTextLength &a1)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR11QTextLength(
    QDataStream *a0,
    QTextLength *a1) {
  return &(operator>>(*a0, *a1));
}

//  QTextLength::~QTextLength()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QTextLengthD1Ev(QTextLength *self) {
  delete self;
}

//  QList<QTextLength>::QList()
extern "C" Q_DECL_EXPORT
QList<QTextLength> *ritual_list_make_QTextLength() {
  return new QList<QTextLength>();
}

//  void QList<QTextLength>::append(const QTextLength &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QTextLength(
    QList<QTextLength> *self,
    const QTextLength *element) {
  self->append(*element);
}

//  qsizetype QList<QTextLength>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QTextLength(const QList<QTextLength> *self) {
  return self->size();
}

//  const QTextLength &QList<QTextLength>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QTextLength *ritual_list_at_QTextLength(
    const QList<QTextLength> *self,
    long long index) {
  return new QTextLength(self->at(index));
}

//  QList<QTextLength>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QTextLength(QList<QTextLength> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QTextLength::QTextLength(const QTextLength &other)
extern "C" Q_DECL_EXPORT
QTextLength *ritual_ZN11QTextLengthC1ERKS_(const QTextLength *other) {
  return new QTextLength(*other);
}

//  reads the data member Type QTextLength::lengthType
extern "C" Q_DECL_EXPORT
QTextLength::Type ritual_get_11QTextLength10lengthType(QTextLength *self) {
  return self->lengthType;
}

//  writes the data member Type QTextLength::lengthType
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextLength10lengthType(
    QTextLength *self,
    QTextLength::Type value) {
  self->lengthType = value;
}

//  reads the data member qreal QTextLength::fixedValueOrPercentage
extern "C" Q_DECL_EXPORT
qreal ritual_get_11QTextLength22fixedValueOrPercentage(QTextLength *self) {
  return self->fixedValueOrPercentage;
}

//  writes the data member qreal QTextLength::fixedValueOrPercentage
extern "C" Q_DECL_EXPORT
void ritual_set_11QTextLength22fixedValueOrPercentage(
    QTextLength *self,
    qreal value) {
  self->fixedValueOrPercentage = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QTextLength, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QTextLength() {
  return new QMetaType(QMetaType::fromType<QTextLength>());
}

//  the QMetaType of QList<QTextLength>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QTextLength() {
  return new QMetaType(QMetaType::fromType<QList<QTextLength>>());
}

//  the QMetaSequence of QList<QTextLength>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QTextLength() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QTextLength>>());
}
