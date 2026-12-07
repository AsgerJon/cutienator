//  Written by dev_tooling.RitualGenerator from the records of
//  QtLocation/qplaceicon.h, Qt 6.12.0. Changes made here are lost.
#include <QtLocation/qplaceicon.h>
#include <QtCore/qsize.h>
#include <QtCore/qurl.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmap.h>
#include <QtCore/qhash.h>
#include <iterator>

//  QPlaceIcon::QPlaceIcon()
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZN10QPlaceIconC1Ev() {
  return new QPlaceIcon();
}

//  QPlaceIcon::QPlaceIcon(const QPlaceIcon &other)
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZN10QPlaceIconC1ERKS_(const QPlaceIcon *other) {
  return new QPlaceIcon(*other);
}

//  QPlaceIcon::QPlaceIcon(QPlaceIcon &&other)
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZN10QPlaceIconC1EOS_(QPlaceIcon *other) {
  return new QPlaceIcon(std::move(*other));
}

//  QPlaceIcon::~QPlaceIcon()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceIconD1Ev(QPlaceIcon *self) {
  delete self;
}

//  QPlaceIcon &QPlaceIcon::operator=(const QPlaceIcon &other)
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZN10QPlaceIconaSERKS_(
    QPlaceIcon *self,
    const QPlaceIcon *other) {
  return &(self->operator=(*other));
}

//  QPlaceIcon &QPlaceIcon::operator=(QPlaceIcon &&other)
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_ZN10QPlaceIconaSEOS_(
    QPlaceIcon *self,
    QPlaceIcon *other) {
  return &(self->operator=(std::move(*other)));
}

//  void QPlaceIcon::swap(QPlaceIcon &other)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceIcon4swapERS_(QPlaceIcon *self, QPlaceIcon *other) {
  self->swap(*other);
}

//  bool operator==(const QPlaceIcon &lhs, const QPlaceIcon &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZeqRK10QPlaceIconS1_(
    const QPlaceIcon *lhs,
    const QPlaceIcon *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const QPlaceIcon &lhs, const QPlaceIcon &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZneRK10QPlaceIconS1_(
    const QPlaceIcon *lhs,
    const QPlaceIcon *rhs) {
  return operator!=(*lhs, *rhs);
}

//  QUrl QPlaceIcon::url(const QSize &size) const
extern "C" Q_DECL_EXPORT
QUrl *ritual_ZNK10QPlaceIcon3urlERK5QSize(
    const QPlaceIcon *self,
    const QSize *size) {
  return new QUrl(self->url(*size));
}

//  QPlaceManager *QPlaceIcon::manager() const
extern "C" Q_DECL_EXPORT
QPlaceManager *ritual_ZNK10QPlaceIcon7managerEv(const QPlaceIcon *self) {
  return self->manager();
}

//  void QPlaceIcon::setManager(QPlaceManager *manager)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceIcon10setManagerEP13QPlaceManager(
    QPlaceIcon *self,
    QPlaceManager *manager) {
  self->setManager(manager);
}

//  QVariantMap QPlaceIcon::parameters() const
extern "C" Q_DECL_EXPORT
QMap<QString, QVariant> *ritual_ZNK10QPlaceIcon10parametersEv(
    const QPlaceIcon *self) {
  return new QMap<QString, QVariant>(self->parameters());
}

//  void QPlaceIcon::setParameters(const QVariantMap &parameters)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QPlaceIcon13setParametersERK4QMapI7QString8QVariantE(
    QPlaceIcon *self,
    const QMap<QString, QVariant> *parameters) {
  self->setParameters(*parameters);
}

//  bool QPlaceIcon::isEmpty() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QPlaceIcon7isEmptyEv(const QPlaceIcon *self) {
  return self->isEmpty();
}

//  bool QPlaceIcon::isEqual(const QPlaceIcon &other) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QPlaceIcon7isEqualERKS_(
    const QPlaceIcon *self,
    const QPlaceIcon *other) {
  return self->isEqual(*other);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  QList<QPlaceIcon>::QList()
extern "C" Q_DECL_EXPORT
QList<QPlaceIcon> *ritual_list_make_QPlaceIcon() {
  return new QList<QPlaceIcon>();
}

//  void QList<QPlaceIcon>::append(const QPlaceIcon &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QPlaceIcon(
    QList<QPlaceIcon> *self,
    const QPlaceIcon *element) {
  self->append(*element);
}

//  qsizetype QList<QPlaceIcon>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QPlaceIcon(const QList<QPlaceIcon> *self) {
  return self->size();
}

//  const QPlaceIcon &QList<QPlaceIcon>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QPlaceIcon *ritual_list_at_QPlaceIcon(
    const QList<QPlaceIcon> *self,
    long long index) {
  return new QPlaceIcon(self->at(index));
}

//  QList<QPlaceIcon>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QPlaceIcon(QList<QPlaceIcon> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QPlaceIcon, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QPlaceIcon() {
  return new QMetaType(QMetaType::fromType<QPlaceIcon>());
}

//  the meta-object moc wrote for QPlaceIcon, which Qt marks Q_GADGET
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QPlaceIcon() {
  return &QPlaceIcon::staticMetaObject;
}

//  the QMetaType of QList<QPlaceIcon>, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QPlaceIcon() {
  return new QMetaType(QMetaType::fromType<QList<QPlaceIcon>>());
}

//  the QMetaSequence of QList<QPlaceIcon>, as QMetaSequence::fromContainer
//      gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QPlaceIcon() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QPlaceIcon>>());
}
