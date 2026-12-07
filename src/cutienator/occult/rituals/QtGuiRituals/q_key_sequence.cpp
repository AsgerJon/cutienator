//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qkeysequence.h, Qt 6.12.0. Changes made here are lost.
#include <QtCore/qglobal.h>
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)
#include <QtGui/qkeysequence.h>
#include <QtCore/qstring.h>
#include <QtCore/qnamespace.h>
#include <QtCore/qvariant.h>
#include <QtCore/qlist.h>

//  QKeySequence::QKeySequence()
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceC1Ev() {
  return new QKeySequence();
}

//  QKeySequence::QKeySequence(const QString &key, SequenceFormat format)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceC1ERK7QStringNS_14SequenceFormatE(
    const QString *key,
    QKeySequence::SequenceFormat format) {
  return new QKeySequence(*key, format);
}

//  QKeySequence::QKeySequence(int k1, int k2, int k3, int k4)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceC1Eiiii(
    int k1,
    int k2,
    int k3,
    int k4) {
  return new QKeySequence(k1, k2, k3, k4);
}

//  QKeySequence::QKeySequence(QKeyCombination k1, QKeyCombination k2,
//      QKeyCombination k3, QKeyCombination k4)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceC1E15QKeyCombinationS0_S0_S0_(
    const QKeyCombination *k1,
    const QKeyCombination *k2,
    const QKeyCombination *k3,
    const QKeyCombination *k4) {
  return new QKeySequence(*k1, *k2, *k3, *k4);
}

//  QKeySequence::QKeySequence(const QKeySequence &ks)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceC1ERKS_(const QKeySequence *ks) {
  return new QKeySequence(*ks);
}

//  QKeySequence::QKeySequence(StandardKey key)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceC1ENS_11StandardKeyE(
    QKeySequence::StandardKey key) {
  return new QKeySequence(key);
}

//  QKeySequence::~QKeySequence()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QKeySequenceD1Ev(QKeySequence *self) {
  delete self;
}

//  int QKeySequence::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QKeySequence5countEv(const QKeySequence *self) {
  return self->count();
}

//  bool QKeySequence::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequence7isEmptyEv(const QKeySequence *self) {
  return self->isEmpty();
}

//  QString QKeySequence::toString(SequenceFormat format) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK12QKeySequence8toStringENS_14SequenceFormatE(
    const QKeySequence *self,
    QKeySequence::SequenceFormat format) {
  return new QString(self->toString(format));
}

//  QKeySequence QKeySequence::fromString(const QString &str, SequenceFormat
//      format)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequence10fromStringERK7QStringNS_14SequenceFormatE(
    const QString *str,
    QKeySequence::SequenceFormat format) {
  return new QKeySequence(QKeySequence::fromString(*str, format));
}

//  QList<QKeySequence> QKeySequence::listFromString(const QString &str,
//      SequenceFormat format)
extern "C" Q_DECL_EXPORT
QList<QKeySequence> *ritual_ZN12QKeySequence14listFromStringERK7QStringNS_14SequenceFormatE(
    const QString *str,
    QKeySequence::SequenceFormat format) {
  return new QList<QKeySequence>(QKeySequence::listFromString(*str, format));
}

//  QString QKeySequence::listToString(const QList<QKeySequence> &list,
//      SequenceFormat format)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QKeySequence12listToStringERK5QListIS_ENS_14SequenceFormatE(
    const QList<QKeySequence> *list,
    QKeySequence::SequenceFormat format) {
  return new QString(QKeySequence::listToString(*list, format));
}

//  SequenceMatch QKeySequence::matches(const QKeySequence &seq) const
extern "C" Q_DECL_EXPORT
QKeySequence::SequenceMatch ritual_ZNK12QKeySequence7matchesERKS_(
    const QKeySequence *self,
    const QKeySequence *seq) {
  return self->matches(*seq);
}

//  QKeySequence QKeySequence::mnemonic(const QString &text)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequence8mnemonicERK7QString(
    const QString *text) {
  return new QKeySequence(QKeySequence::mnemonic(*text));
}

//  QList<QKeySequence> QKeySequence::keyBindings(StandardKey key)
extern "C" Q_DECL_EXPORT
QList<QKeySequence> *ritual_ZN12QKeySequence11keyBindingsENS_11StandardKeyE(
    QKeySequence::StandardKey key) {
  return new QList<QKeySequence>(QKeySequence::keyBindings(key));
}

//  QVariant QKeySequence::operator QVariant() const
extern "C" Q_DECL_EXPORT
QVariant *ritual_ZNK12QKeySequencecv8QVariantEv(const QKeySequence *self) {
  return new QVariant(self->operator QVariant());
}

//  QKeyCombination QKeySequence::operator[](uint i) const
extern "C" Q_DECL_EXPORT
QKeyCombination *ritual_ZNK12QKeySequenceixEj(
    const QKeySequence *self,
    uint i) {
  return new QKeyCombination(self->operator[](i));
}

//  QKeySequence &QKeySequence::operator=(const QKeySequence &other)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceaSERKS_(
    QKeySequence *self,
    const QKeySequence *other) {
  return &(self->operator=(*other));
}

//  QKeySequence &QKeySequence::operator=(QKeySequence &&other)
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_ZN12QKeySequenceaSEOS_(
    QKeySequence *self,
    QKeySequence *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QKeySequence::swap(QKeySequence &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QKeySequence4swapERS_(
    QKeySequence *self,
    QKeySequence *other) {
  self->swap(*other);
}

//  bool QKeySequence::operator==(const QKeySequence &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequenceeqERKS_(
    const QKeySequence *self,
    const QKeySequence *other) {
  return self->operator==(*other);
}

//  bool QKeySequence::operator!=(const QKeySequence &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequenceneERKS_(
    const QKeySequence *self,
    const QKeySequence *other) {
  return self->operator!=(*other);
}

//  bool QKeySequence::operator<(const QKeySequence &ks) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequenceltERKS_(
    const QKeySequence *self,
    const QKeySequence *ks) {
  return self->operator<(*ks);
}

//  bool QKeySequence::operator>(const QKeySequence &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequencegtERKS_(
    const QKeySequence *self,
    const QKeySequence *other) {
  return self->operator>(*other);
}

//  bool QKeySequence::operator<=(const QKeySequence &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequenceleERKS_(
    const QKeySequence *self,
    const QKeySequence *other) {
  return self->operator<=(*other);
}

//  bool QKeySequence::operator>=(const QKeySequence &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequencegeERKS_(
    const QKeySequence *self,
    const QKeySequence *other) {
  return self->operator>=(*other);
}

//  bool QKeySequence::isDetached() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QKeySequence10isDetachedEv(const QKeySequence *self) {
  return self->isDetached();
}

//  int QKeySequence::assign(const QString &str)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QKeySequence6assignERK7QString(
    QKeySequence *self,
    const QString *str) {
  return self->assign(*str);
}

//  int QKeySequence::assign(const QString &str, SequenceFormat format)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QKeySequence6assignERK7QStringNS_14SequenceFormatE(
    QKeySequence *self,
    const QString *str,
    QKeySequence::SequenceFormat format) {
  return self->assign(*str, format);
}

//  void QKeySequence::setKey(QKeyCombination key, int index)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QKeySequence6setKeyE15QKeyCombinationi(
    QKeySequence *self,
    const QKeyCombination *key,
    int index) {
  self->setKey(*key, index);
}

//  QDataStream &operator<<(QDataStream &in, const QKeySequence &ks)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZlsR11QDataStreamRK12QKeySequence(
    QDataStream *in,
    const QKeySequence *ks) {
  return &(operator<<(*in, *ks));
}

//  QDataStream &operator>>(QDataStream &in, QKeySequence &ks)
extern "C" Q_DECL_EXPORT
QDataStream *ritual_ZrsR11QDataStreamR12QKeySequence(
    QDataStream *in,
    QKeySequence *ks) {
  return &(operator>>(*in, *ks));
}

//  DataPtr &QKeySequence::data_ptr()
extern "C" Q_DECL_EXPORT
QKeySequence::DataPtr *ritual_ZN12QKeySequence8data_ptrEv(
    QKeySequence *self) {
  return &(self->data_ptr());
}

//  QList<QKeySequence>::QList()
extern "C" Q_DECL_EXPORT
QList<QKeySequence> *ritual_list_make_QKeySequence() {
  return new QList<QKeySequence>();
}

//  void QList<QKeySequence>::append(const QKeySequence &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QKeySequence(
    QList<QKeySequence> *self,
    const QKeySequence *element) {
  self->append(*element);
}

//  qsizetype QList<QKeySequence>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QKeySequence(const QList<QKeySequence> *self) {
  return self->size();
}

//  const QKeySequence &QList<QKeySequence>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QKeySequence *ritual_list_at_QKeySequence(
    const QList<QKeySequence> *self,
    long long index) {
  return new QKeySequence(self->at(index));
}

//  QList<QKeySequence>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QKeySequence(QList<QKeySequence> *self) {
  delete self;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)

//  reads the data member QKeySequencePrivate * QKeySequence::d
extern "C" Q_DECL_EXPORT
QKeySequencePrivate *ritual_get_12QKeySequence1d(QKeySequence *self) {
  return self->d;
}

//  writes the data member QKeySequencePrivate * QKeySequence::d
extern "C" Q_DECL_EXPORT
void ritual_set_12QKeySequence1d(
    QKeySequence *self,
    QKeySequencePrivate *value) {
  self->d = value;
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(shortcut)
#if QT_CONFIG(shortcut)

//  the QMetaType of QKeySequence, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QKeySequence() {
  return new QMetaType(QMetaType::fromType<QKeySequence>());
}

//  the meta-object moc wrote for QKeySequence, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QKeySequence() {
  return &QKeySequence::staticMetaObject;
}

//  the QMetaType of QList<QKeySequence>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QKeySequence() {
  return new QMetaType(QMetaType::fromType<QList<QKeySequence>>());
}

//  the QMetaSequence of QList<QKeySequence>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QKeySequence() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QKeySequence>>());
}

#endif  // QT_CONFIG(shortcut)
#endif  // QT_CONFIG(shortcut)
