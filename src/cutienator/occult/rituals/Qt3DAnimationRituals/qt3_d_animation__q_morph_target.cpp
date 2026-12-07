//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DAnimation/qmorphtarget.h, Qt 6.12.0. Changes made here are lost.
#include <Qt3DAnimation/qmorphtarget.h>
#include <QtCore/qstring.h>
#include <QtCore/qlist.h>
#include <QtCore/QList>
#include <Qt3DCore/Qt3DCore>

//  const QMetaObject *Qt3DAnimation::QMorphTarget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK13Qt3DAnimation12QMorphTarget10metaObjectEv(
    const Qt3DAnimation::QMorphTarget *self) {
  return self->metaObject();
}

//  void *Qt3DAnimation::QMorphTarget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN13Qt3DAnimation12QMorphTarget11qt_metacastEPKc(
    Qt3DAnimation::QMorphTarget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int Qt3DAnimation::QMorphTarget::qt_metacall(QMetaObject::Call a0, int
//      a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN13Qt3DAnimation12QMorphTarget11qt_metacallEN11QMetaObject4CallEiPPv(
    Qt3DAnimation::QMorphTarget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString Qt3DAnimation::QMorphTarget::tr(const char *s, const char *c, int
//      n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN13Qt3DAnimation12QMorphTarget2trEPKcS2_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(Qt3DAnimation::QMorphTarget::tr(s, c, n));
}

//  Qt3DAnimation::QMorphTarget::QMorphTarget(QObject *parent)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_ZN13Qt3DAnimation12QMorphTargetC1EP7QObject(
    QObject *parent) {
  return new Qt3DAnimation::QMorphTarget(parent);
}

//  QList<Qt3DCore::QAttribute *>
//      Qt3DAnimation::QMorphTarget::attributeList() const
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAttribute *> *ritual_ZNK13Qt3DAnimation12QMorphTarget13attributeListEv(
    const Qt3DAnimation::QMorphTarget *self) {
  return new QList<Qt3DCore::QAttribute *>(self->attributeList());
}

//  QStringList Qt3DAnimation::QMorphTarget::attributeNames() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK13Qt3DAnimation12QMorphTarget14attributeNamesEv(
    const Qt3DAnimation::QMorphTarget *self) {
  return new QList<QString>(self->attributeNames());
}

//  void Qt3DAnimation::QMorphTarget::setAttributes(const
//      QList<Qt3DCore::QAttribute *> &attributes)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget13setAttributesERK5QListIPN8Qt3DCore10QAttributeEE(
    Qt3DAnimation::QMorphTarget *self,
    const QList<Qt3DCore::QAttribute *> *attributes) {
  self->setAttributes(*attributes);
}

//  void Qt3DAnimation::QMorphTarget::addAttribute(Qt3DCore::QAttribute
//      *attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget12addAttributeEPN8Qt3DCore10QAttributeE(
    Qt3DAnimation::QMorphTarget *self,
    Qt3DCore::QAttribute *attribute) {
  self->addAttribute(attribute);
}

//  void Qt3DAnimation::QMorphTarget::removeAttribute(Qt3DCore::QAttribute
//      *attribute)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget15removeAttributeEPN8Qt3DCore10QAttributeE(
    Qt3DAnimation::QMorphTarget *self,
    Qt3DCore::QAttribute *attribute) {
  self->removeAttribute(attribute);
}

//  QMorphTarget
//      *Qt3DAnimation::QMorphTarget::fromGeometry(Qt3DCore::QGeometry
//      *geometry, const QStringList &attributes)
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_ZN13Qt3DAnimation12QMorphTarget12fromGeometryEPN8Qt3DCore9QGeometryERK5QListI7QStringE(
    Qt3DCore::QGeometry *geometry,
    const QList<QString> *attributes) {
  return Qt3DAnimation::QMorphTarget::fromGeometry(geometry, *attributes);
}

//  void Qt3DAnimation::QMorphTarget::attributeNamesChanged(const QStringList
//      &attributeNames)
extern "C" Q_DECL_EXPORT
void ritual_ZN13Qt3DAnimation12QMorphTarget21attributeNamesChangedERK5QListI7QStringE(
    Qt3DAnimation::QMorphTarget *self,
    const QList<QString> *attributeNames) {
  self->attributeNamesChanged(*attributeNames);
}

//  QMorphTargetPrivate *Qt3DAnimation::QMorphTarget::d_func()
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTargetPrivate *ritual_ZN13Qt3DAnimation12QMorphTarget6d_funcEv(
    Qt3DAnimation::QMorphTarget *self) {
  return self->d_func();
}

//  const QMorphTargetPrivate *Qt3DAnimation::QMorphTarget::d_func() const
extern "C" Q_DECL_EXPORT
const Qt3DAnimation::QMorphTargetPrivate *ritual_ZNK13Qt3DAnimation12QMorphTarget6d_funcEv(
    const Qt3DAnimation::QMorphTarget *self) {
  return self->d_func();
}

//  a QList<Qt3DCore::QAttribute *> a ritual of Qt3DAnimation::QMorphTarget
//      gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DAnimation_QMorphTarget__QList_Qt3DCore_QAttribute(
    QList<Qt3DCore::QAttribute *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<Qt3DAnimation::QMorphTarget *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DAnimation::QMorphTarget *> *ritual_list_make_Qt3DAnimation__QMorphTarget_ptr() {
  return new QList<Qt3DAnimation::QMorphTarget *>();
}

//  void QList<Qt3DAnimation::QMorphTarget *>::append(const
//      Qt3DAnimation::QMorphTarget * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DAnimation__QMorphTarget_ptr(
    QList<Qt3DAnimation::QMorphTarget *> *self,
    Qt3DAnimation::QMorphTarget *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DAnimation::QMorphTarget *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DAnimation__QMorphTarget_ptr(
    const QList<Qt3DAnimation::QMorphTarget *> *self) {
  return self->size();
}

//  const Qt3DAnimation::QMorphTarget * &QList<Qt3DAnimation::QMorphTarget
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DAnimation::QMorphTarget *ritual_list_at_Qt3DAnimation__QMorphTarget_ptr(
    const QList<Qt3DAnimation::QMorphTarget *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DAnimation::QMorphTarget *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DAnimation__QMorphTarget_ptr(
    QList<Qt3DAnimation::QMorphTarget *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QList<Qt3DAnimation::QMorphTarget *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DAnimation__QMorphTarget_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DAnimation::QMorphTarget *>>());
}

//  the QMetaSequence of QList<Qt3DAnimation::QMorphTarget *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DAnimation__QMorphTarget_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DAnimation::QMorphTarget *>>());
}
