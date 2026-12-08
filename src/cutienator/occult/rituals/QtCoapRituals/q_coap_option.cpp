//  Written by dev_tooling.RitualGenerator from the records of
//  QtCoap/qcoapoption.h, Qt 6.12.0. Changes made here are lost.
#include <QtCoap/qcoapoption.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/qmetatype.h>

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

//  the QMetaType of QCoapOption, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QCoapOption() {
  return new QMetaType(QMetaType::fromType<QCoapOption>());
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
