//  Written by dev_tooling.RitualGenerator from the records of
//  QtNetwork/qsslkeyingmaterial.h, Qt 6.12.0. Changes made here are lost.
#include <QtNetwork/qtnetworkglobal.h>
#if QT_CONFIG(ssl)
#if QT_CONFIG(ssl)
#include <QtNetwork/qsslkeyingmaterial.h>
#include <QtCore/qbytearray.h>
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  QSslKeyingMaterial::QSslKeyingMaterial()
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZN18QSslKeyingMaterialC1Ev() {
  return new QSslKeyingMaterial();
}

//  QSslKeyingMaterial::QSslKeyingMaterial(const QByteArray &label, qsizetype
//      size)
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZN18QSslKeyingMaterialC1ERK10QByteArrayx(
    const QByteArray *label,
    qsizetype size) {
  return new QSslKeyingMaterial(*label, size);
}

//  QSslKeyingMaterial::QSslKeyingMaterial(const QByteArray &label, qsizetype
//      size, const QByteArray &context)
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZN18QSslKeyingMaterialC1ERK10QByteArrayxS2_(
    const QByteArray *label,
    qsizetype size,
    const QByteArray *context) {
  return new QSslKeyingMaterial(*label, size, *context);
}

//  QSslKeyingMaterial::QSslKeyingMaterial(const QSslKeyingMaterial &other)
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZN18QSslKeyingMaterialC1ERKS_(
    const QSslKeyingMaterial *other) {
  return new QSslKeyingMaterial(*other);
}

//  QSslKeyingMaterial &QSslKeyingMaterial::operator=(const
//      QSslKeyingMaterial &other)
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZN18QSslKeyingMaterialaSERKS_(
    QSslKeyingMaterial *self,
    const QSslKeyingMaterial *other) {
  return &(self->operator=(*other));
}

//  QSslKeyingMaterial::QSslKeyingMaterial(QSslKeyingMaterial &&other)
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZN18QSslKeyingMaterialC1EOS_(
    QSslKeyingMaterial *other) {
  return new QSslKeyingMaterial(std::move(*other));
}

//  QSslKeyingMaterial &QSslKeyingMaterial::operator=(QSslKeyingMaterial
//      &&other)
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZN18QSslKeyingMaterialaSEOS_(
    QSslKeyingMaterial *self,
    QSslKeyingMaterial *other) {
  return &(self->operator=(std::move(*other)));
}

//  QSslKeyingMaterial::~QSslKeyingMaterial()
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSslKeyingMaterialD1Ev(QSslKeyingMaterial *self) {
  delete self;
}

//  bool QSslKeyingMaterial::isValid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK18QSslKeyingMaterial7isValidEv(
    const QSslKeyingMaterial *self) {
  return self->isValid();
}

//  QByteArray QSslKeyingMaterial::label() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QSslKeyingMaterial5labelEv(
    const QSslKeyingMaterial *self) {
  return new QByteArray(self->label());
}

//  QByteArray QSslKeyingMaterial::context() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QSslKeyingMaterial7contextEv(
    const QSslKeyingMaterial *self) {
  return new QByteArray(self->context());
}

//  QByteArray QSslKeyingMaterial::value() const
extern "C" Q_DECL_EXPORT
QByteArray *ritual_ZNK18QSslKeyingMaterial5valueEv(
    const QSslKeyingMaterial *self) {
  return new QByteArray(self->value());
}

//  qsizetype QSslKeyingMaterial::requestedSize() const
extern "C" Q_DECL_EXPORT
qsizetype ritual_ZNK18QSslKeyingMaterial13requestedSizeEv(
    const QSslKeyingMaterial *self) {
  return self->requestedSize();
}

//  QSslKeyingMaterial QSslKeyingMaterial::clone() const
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_ZNK18QSslKeyingMaterial5cloneEv(
    const QSslKeyingMaterial *self) {
  return new QSslKeyingMaterial(self->clone());
}

//  void QSslKeyingMaterial::swap(QSslKeyingMaterial &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN18QSslKeyingMaterial4swapERS_(
    QSslKeyingMaterial *self,
    QSslKeyingMaterial *other) {
  self->swap(*other);
}

//  bool operator==(const QSslKeyingMaterial &lhs, const QSslKeyingMaterial
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK18QSslKeyingMaterialS1_(
    const QSslKeyingMaterial *lhs,
    const QSslKeyingMaterial *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QSslKeyingMaterial &lhs, const QSslKeyingMaterial
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK18QSslKeyingMaterialS1_(
    const QSslKeyingMaterial *lhs,
    const QSslKeyingMaterial *rhs) {
  return operator!=(*lhs, *rhs);
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug debug, const QSslKeyingMaterial &keying)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugRK18QSslKeyingMaterial(
    const QDebug *debug,
    const QSslKeyingMaterial *keying) {
  return new QDebug(operator<<(*debug, *keying));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QList<QSslKeyingMaterial>::QList()
extern "C" Q_DECL_EXPORT
QList<QSslKeyingMaterial> *ritual_list_make_QSslKeyingMaterial() {
  return new QList<QSslKeyingMaterial>();
}

//  void QList<QSslKeyingMaterial>::append(const QSslKeyingMaterial &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSslKeyingMaterial(
    QList<QSslKeyingMaterial> *self,
    const QSslKeyingMaterial *element) {
  self->append(*element);
}

//  qsizetype QList<QSslKeyingMaterial>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSslKeyingMaterial(
    const QList<QSslKeyingMaterial> *self) {
  return self->size();
}

//  const QSslKeyingMaterial &QList<QSslKeyingMaterial>::at(qsizetype i)
//      const
extern "C" Q_DECL_EXPORT
QSslKeyingMaterial *ritual_list_at_QSslKeyingMaterial(
    const QList<QSslKeyingMaterial> *self,
    long long index) {
  return new QSslKeyingMaterial(self->at(index));
}

//  QList<QSslKeyingMaterial>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSslKeyingMaterial(QList<QSslKeyingMaterial> *self) {
  delete self;
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(ssl)
#if QT_CONFIG(ssl)

//  reads the data member QByteArray QSslKeyingMaterial::m_label
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QSslKeyingMaterial7m_label(
    QSslKeyingMaterial *self) {
  return &self->m_label;
}

//  writes the data member QByteArray QSslKeyingMaterial::m_label
extern "C" Q_DECL_EXPORT
void ritual_set_18QSslKeyingMaterial7m_label(
    QSslKeyingMaterial *self,
    const QByteArray *value) {
  self->m_label = *value;
}

//  reads the data member QByteArray QSslKeyingMaterial::m_context
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QSslKeyingMaterial9m_context(
    QSslKeyingMaterial *self) {
  return &self->m_context;
}

//  writes the data member QByteArray QSslKeyingMaterial::m_context
extern "C" Q_DECL_EXPORT
void ritual_set_18QSslKeyingMaterial9m_context(
    QSslKeyingMaterial *self,
    const QByteArray *value) {
  self->m_context = *value;
}

//  reads the data member QByteArray QSslKeyingMaterial::m_value
extern "C" Q_DECL_EXPORT
QByteArray *ritual_get_18QSslKeyingMaterial7m_value(
    QSslKeyingMaterial *self) {
  return &self->m_value;
}

//  writes the data member QByteArray QSslKeyingMaterial::m_value
extern "C" Q_DECL_EXPORT
void ritual_set_18QSslKeyingMaterial7m_value(
    QSslKeyingMaterial *self,
    const QByteArray *value) {
  self->m_value = *value;
}

//  reads the data member qsizetype QSslKeyingMaterial::m_requestedSize
extern "C" Q_DECL_EXPORT
qsizetype ritual_get_18QSslKeyingMaterial15m_requestedSize(
    QSslKeyingMaterial *self) {
  return self->m_requestedSize;
}

//  writes the data member qsizetype QSslKeyingMaterial::m_requestedSize
extern "C" Q_DECL_EXPORT
void ritual_set_18QSslKeyingMaterial15m_requestedSize(
    QSslKeyingMaterial *self,
    qsizetype value) {
  self->m_requestedSize = value;
}

//  reads the data member void * QSslKeyingMaterial::m_reserved
extern "C" Q_DECL_EXPORT
void *ritual_get_18QSslKeyingMaterial10m_reserved(QSslKeyingMaterial *self) {
  return self->m_reserved;
}

//  writes the data member void * QSslKeyingMaterial::m_reserved
extern "C" Q_DECL_EXPORT
void ritual_set_18QSslKeyingMaterial10m_reserved(
    QSslKeyingMaterial *self,
    void *value) {
  self->m_reserved = value;
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(ssl)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(ssl)
#if QT_CONFIG(ssl)

//  the QMetaType of QSslKeyingMaterial, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSslKeyingMaterial() {
  return new QMetaType(QMetaType::fromType<QSslKeyingMaterial>());
}

//  the QMetaType of QList<QSslKeyingMaterial>, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSslKeyingMaterial() {
  return new QMetaType(QMetaType::fromType<QList<QSslKeyingMaterial>>());
}

//  the QMetaSequence of QList<QSslKeyingMaterial>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSslKeyingMaterial() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSslKeyingMaterial>>());
}

#endif  // QT_CONFIG(ssl)
#endif  // QT_CONFIG(ssl)
