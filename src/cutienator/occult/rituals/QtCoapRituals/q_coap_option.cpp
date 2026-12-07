//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/qcoapoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtCoap/qcoapoption.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCoap/private/qcoapoption_p.h>
#include <QtCore/qdebug.h>
#include <QtCore/qloggingcategory.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtcoap/src/coap/qcoapoption.cpp, line 344, as _ZN11QCoapOption6d_funcEv
inline QCoapOptionPrivate *QCoapOption::d_func()
{
    return d_ptr;
}
//  -----------------------------------------------------------------------

//  QCoapOption::QCoapOption(OptionName name, const QByteArray &opaqueValue)
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_ZN11QCoapOptionC1ENS_10OptionNameERK10QByteArray(
    QCoapOption::OptionName name,
    const QByteArray *opaqueValue) {
  return new QCoapOption(name, *opaqueValue);
}

//  QCoapOption::QCoapOption(OptionName name, const QString &stringValue)
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_ZN11QCoapOptionC1ENS_10OptionNameERK7QString(
    QCoapOption::OptionName name,
    const QString *stringValue) {
  return new QCoapOption(name, *stringValue);
}

//  QCoapOption::QCoapOption(OptionName name, quint32 intValue)
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_ZN11QCoapOptionC1ENS_10OptionNameEj(
    QCoapOption::OptionName name,
    quint32 intValue) {
  return new QCoapOption(name, intValue);
}

//  QCoapOption::QCoapOption(const QCoapOption &other)
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_ZN11QCoapOptionC1ERKS_(const QCoapOption *other) {
  return new QCoapOption(*other);
}

//  QCoapOption::QCoapOption(QCoapOption &&other)
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_ZN11QCoapOptionC1EOS_(QCoapOption *other) {
  return new QCoapOption(std::move(*other));
}

//  QCoapOption::~QCoapOption()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QCoapOptionD1Ev(QCoapOption *self) {
  delete self;
}

//  QCoapOption &QCoapOption::operator=(const QCoapOption &other)
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_ZN11QCoapOptionaSERKS_(
    QCoapOption *self,
    const QCoapOption *other) {
  return &(self->operator=(*other));
}

//  QCoapOption &QCoapOption::operator=(QCoapOption &&other)
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_ZN11QCoapOptionaSEOS_(
    QCoapOption *self,
    QCoapOption *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QCoapOption::swap(QCoapOption &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QCoapOption4swapERS_(QCoapOption *self, QCoapOption *other) {
  self->swap(*other);
}

//  QByteArray QCoapOption::opaqueValue() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK11QCoapOption11opaqueValueEv(const QCoapOption *self) {
  return new QByteArray(self->opaqueValue());
}

//  quint32 QCoapOption::uintValue() const
extern "C" Q_DECL_EXPORT
quint32 ritual_ZNK11QCoapOption9uintValueEv(const QCoapOption *self) {
  return self->uintValue();
}

//  QString QCoapOption::stringValue() const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK11QCoapOption11stringValueEv(const QCoapOption *self) {
  return new QString(self->stringValue());
}

//  int QCoapOption::length() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QCoapOption6lengthEv(const QCoapOption *self) {
  return self->length();
}

//  OptionName QCoapOption::name() const
extern "C" Q_DECL_EXPORT
QCoapOption::OptionName ritual_ZNK11QCoapOption4nameEv(
    const QCoapOption *self) {
  return self->name();
}

//  bool QCoapOption::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QCoapOption7isValidEv(const QCoapOption *self) {
  return self->isValid();
}

//  bool QCoapOption::operator==(const QCoapOption &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QCoapOptioneqERKS_(
    const QCoapOption *self,
    const QCoapOption *other) {
  return self->operator==(*other);
}

//  bool QCoapOption::operator!=(const QCoapOption &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QCoapOptionneERKS_(
    const QCoapOption *self,
    const QCoapOption *other) {
  return self->operator!=(*other);
}

//  QCoapOptionPrivate *QCoapOption::d_func()
extern "C" Q_DECL_EXPORT
QCoapOptionPrivate *ritual_ZN11QCoapOption6d_funcEv(QCoapOption *self) {
  return self->d_func();
}

//  const QCoapOptionPrivate *QCoapOption::d_func() const
extern "C" Q_DECL_EXPORT
const QCoapOptionPrivate *ritual_ZNK11QCoapOption6d_funcEv(
    const QCoapOption *self) {
  return self->d_func();
}

//  QList<QCoapOption>::QList()
extern "C" Q_DECL_EXPORT
QList<QCoapOption> *ritual_list_make_QCoapOption() {
  return new QList<QCoapOption>();
}

//  void QList<QCoapOption>::append(const QCoapOption &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QCoapOption(
    QList<QCoapOption> *self,
    const QCoapOption *element) {
  self->append(*element);
}

//  qsizetype QList<QCoapOption>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QCoapOption(const QList<QCoapOption> *self) {
  return self->size();
}

//  const QCoapOption &QList<QCoapOption>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QCoapOption *ritual_list_at_QCoapOption(
    const QList<QCoapOption> *self,
    long long index) {
  return new QCoapOption(self->at(index));
}

//  QList<QCoapOption>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QCoapOption(QList<QCoapOption> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member QCoapOptionPrivate * QCoapOption::d_ptr
extern "C" Q_DECL_EXPORT
QCoapOptionPrivate *ritual_get_11QCoapOption5d_ptr(QCoapOption *self) {
  return self->d_ptr;
}

//  writes the data member QCoapOptionPrivate * QCoapOption::d_ptr
extern "C" Q_DECL_EXPORT
void ritual_set_11QCoapOption5d_ptr(
    QCoapOption *self,
    QCoapOptionPrivate *value) {
  self->d_ptr = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QCoapOption, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapOption() {
  return new QMetaType(QMetaType::fromType<QCoapOption>());
}

//  the QMetaType of QList<QCoapOption>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QCoapOption() {
  return new QMetaType(QMetaType::fromType<QList<QCoapOption>>());
}

//  the QMetaSequence of QList<QCoapOption>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QCoapOption() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QCoapOption>>());
}
