//  Written by dev_tooling.RitualGenerator from the records of
//  QtCore/6.12.0/QtCore/private/qlocale_p.h, Qt 6.12.0. Changes made here
//  are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCore/QtCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/private/qlocale_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstringview.h>
#include <QtCore/qstring.h>

//  QLocaleData::DigitSequence::DigitSequence(const DigitSequence &a0)
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZN11QLocaleData13DigitSequenceC1ERKS0_(
    const QLocaleData::DigitSequence *a0) {
  return new QLocaleData::DigitSequence(*a0);
}

//  QLocaleData::DigitSequence::DigitSequence(DigitSequence &&a0)
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZN11QLocaleData13DigitSequenceC1EOS0_(
    QLocaleData::DigitSequence *a0) {
  return new QLocaleData::DigitSequence(std::move(*a0));
}

//  DigitSequence &QLocaleData::DigitSequence::operator=(const DigitSequence
//      &a0)
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZN11QLocaleData13DigitSequenceaSERKS0_(
    QLocaleData::DigitSequence *self,
    const QLocaleData::DigitSequence *a0) {
  return &(self->operator=(*a0));
}

//  DigitSequence &QLocaleData::DigitSequence::operator=(DigitSequence &&a0)
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZN11QLocaleData13DigitSequenceaSEOS0_(
    QLocaleData::DigitSequence *self,
    QLocaleData::DigitSequence *a0) {
  return &(self->operator=(std::move(*a0)));
}

//  QLocaleData::DigitSequence::~DigitSequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QLocaleData13DigitSequenceD1Ev(
    QLocaleData::DigitSequence *self) {
  delete self;
}

//  qsizetype QLocaleData::DigitSequence::endIndex() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QLocaleData13DigitSequence8endIndexEv(
    const QLocaleData::DigitSequence *self) {
  return self->endIndex();
}

//  qsizetype QLocaleData::DigitSequence::size() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK11QLocaleData13DigitSequence4sizeEv(
    const QLocaleData::DigitSequence *self) {
  return self->size();
}

//  bool QLocaleData::DigitSequence::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QLocaleData13DigitSequence7isEmptyEv(
    const QLocaleData::DigitSequence *self) {
  return self->isEmpty();
}

//  bool QLocaleData::DigitSequence::hasSign() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QLocaleData13DigitSequence7hasSignEv(
    const QLocaleData::DigitSequence *self) {
  return self->hasSign();
}

//  void QLocaleData::DigitSequence::transcribeTo(CharBuff *buff) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK11QLocaleData13DigitSequence12transcribeToEP15QVarLengthArrayIcLx256EE(
    const QLocaleData::DigitSequence *self,
    QLocaleData::CharBuff *buff) {
  self->transcribeTo(buff);
}

//  DigitSequence QLocaleData::DigitSequence::first(qsizetype count) const
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZNK11QLocaleData13DigitSequence5firstEx(
    const QLocaleData::DigitSequence *self,
    qsizetype count) {
  return new QLocaleData::DigitSequence(self->first(count));
}

//  DigitSequence QLocaleData::DigitSequence::last(qsizetype count) const
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZNK11QLocaleData13DigitSequence4lastEx(
    const QLocaleData::DigitSequence *self,
    qsizetype count) {
  return new QLocaleData::DigitSequence(self->last(count));
}

//  DigitSequence QLocaleData::DigitSequence::sliced(qsizetype from) const
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZNK11QLocaleData13DigitSequence6slicedEx(
    const QLocaleData::DigitSequence *self,
    qsizetype from) {
  return new QLocaleData::DigitSequence(self->sliced(from));
}

//  DigitSequence QLocaleData::DigitSequence::sliced(qsizetype from,
//      qsizetype count) const
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZNK11QLocaleData13DigitSequence6slicedExx(
    const QLocaleData::DigitSequence *self,
    qsizetype from,
    qsizetype count) {
  return new QLocaleData::DigitSequence(self->sliced(from, count));
}

//  QStringView QLocaleData::DigitSequence::used(const QStringView text,
//      qsizetype from) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QLocaleData13DigitSequence4usedE11QStringViewx(
    const QLocaleData::DigitSequence *self,
    const QString *text,
    qsizetype from) {
  return new QString(self->used(QStringView(*text), from).toString());
}

//  QStringView QLocaleData::DigitSequence::used(const QStringView text)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QLocaleData13DigitSequence4usedE11QStringView(
    const QLocaleData::DigitSequence *self,
    const QString *text) {
  return new QString(self->used(QStringView(*text)).toString());
}

//  QLocaleData::DigitSequence::DigitSequence(QByteArray &&digs,
//      QList<qsizetype> &&bounds, char sgn)
extern "C" Q_DECL_EXPORT
QLocaleData::DigitSequence *ritual_ZN11QLocaleData13DigitSequenceC1EO10QByteArrayO5QListIxEc(
    QByteArray *digs,
    QList<qsizetype> *bounds,
    char sgn) {
  return new QLocaleData::DigitSequence(
      std::move(*digs),
      std::move(*bounds),
      sgn);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qbytearray.h>
#include <QtCore/qlist.h>

//  reads the data member QByteArray QLocaleData::DigitSequence::digits
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_11QLocaleData13DigitSequence6digits(
    QLocaleData::DigitSequence *self) {
  return &self->digits;
}

//  writes the data member QByteArray QLocaleData::DigitSequence::digits
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData13DigitSequence6digits(
    QLocaleData::DigitSequence *self,
    const QByteArray *value) {
  self->digits = *value;
}

//  reads the data member QList<qsizetype>
//      QLocaleData::DigitSequence::digitBounds
extern "C" Q_DECL_EXPORT
QList<long long> *ritual_get_11QLocaleData13DigitSequence11digitBounds(
    QLocaleData::DigitSequence *self) {
  return &self->digitBounds;
}

//  writes the data member QList<qsizetype>
//      QLocaleData::DigitSequence::digitBounds
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData13DigitSequence11digitBounds(
    QLocaleData::DigitSequence *self,
    const QList<long long> *value) {
  self->digitBounds = *value;
}

//  reads the data member char QLocaleData::DigitSequence::sign
extern "C" Q_DECL_EXPORT
char ritual_get_11QLocaleData13DigitSequence4sign(
    QLocaleData::DigitSequence *self) {
  return self->sign;
}

//  writes the data member char QLocaleData::DigitSequence::sign
extern "C" Q_DECL_EXPORT
void ritual_set_11QLocaleData13DigitSequence4sign(
    QLocaleData::DigitSequence *self,
    char value) {
  self->sign = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QLocaleData::DigitSequence, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QLocaleData_DigitSequence() {
  return new QMetaType(QMetaType::fromType<QLocaleData::DigitSequence>());
}
