//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/qset.h>
#include <iterator>
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/ssg/qssgrendergraphobject.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qdebug.h>
#include <QtCore/qlist.h>

//  bool QSSGRenderGraphObject::isNodeType(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject10isNodeTypeENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isNodeType(type);
}

//  bool QSSGRenderGraphObject::isLight(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject7isLightENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isLight(type);
}

//  bool QSSGRenderGraphObject::isCamera(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject8isCameraENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isCamera(type);
}

//  bool QSSGRenderGraphObject::isMaterial(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject10isMaterialENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isMaterial(type);
}

//  bool QSSGRenderGraphObject::isTexture(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject9isTextureENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isTexture(type);
}

//  bool QSSGRenderGraphObject::isRenderable(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject12isRenderableENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isRenderable(type);
}

//  bool QSSGRenderGraphObject::isResource(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject10isResourceENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isResource(type);
}

//  bool QSSGRenderGraphObject::isExtension(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject11isExtensionENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isExtension(type);
}

//  bool QSSGRenderGraphObject::isUserType(Type type)
extern "C" Q_DECL_EXPORT
bool ritual_ZN21QSSGRenderGraphObject10isUserTypeENS_4TypeE(
    QSSGRenderGraphObject::Type type) {
  return QSSGRenderGraphObject::isUserType(type);
}

//  bool QSSGRenderGraphObject::hasGraphicsResources() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK21QSSGRenderGraphObject20hasGraphicsResourcesEv(
    const QSSGRenderGraphObject *self) {
  return self->hasGraphicsResources();
}

//  QSSGRenderGraphObject::~QSSGRenderGraphObject()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGRenderGraphObjectD1Ev(QSSGRenderGraphObject *self) {
  delete self;
}

#if !defined(QT_NO_DEBUG_STREAM)
//  QDebug operator<<(QDebug stream, QSSGRenderGraphObject::Type type)
extern "C" Q_DECL_EXPORT
QDebug *ritual_Zls6QDebugN21QSSGRenderGraphObject4TypeE(
    const QDebug *stream,
    QSSGRenderGraphObject::Type type) {
  return new QDebug(operator<<(*stream, type));
}
#endif  // !defined(QT_NO_DEBUG_STREAM)

//  QSSGRenderGraphObject::QSSGRenderGraphObject(QSSGRenderGraphObject::Type
//      inType)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN21QSSGRenderGraphObjectC1ENS_4TypeE(
    QSSGRenderGraphObject::Type inType) {
  return new QSSGRenderGraphObject(inType);
}

//  QSSGRenderGraphObject::QSSGRenderGraphObject(QSSGRenderGraphObject::Type
//      inType, FlagT inFlags)
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_ZN21QSSGRenderGraphObjectC1ENS_4TypeEj(
    QSSGRenderGraphObject::Type inType,
    QSSGRenderGraphObject::FlagT inFlags) {
  return new QSSGRenderGraphObject(inType, inFlags);
}

//  QList<QSSGRenderGraphObject *>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGRenderGraphObject *> *ritual_list_make_QSSGRenderGraphObject_ptr() {
  return new QList<QSSGRenderGraphObject *>();
}

//  void QList<QSSGRenderGraphObject *>::append(const QSSGRenderGraphObject *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGRenderGraphObject_ptr(
    QList<QSSGRenderGraphObject *> *self,
    QSSGRenderGraphObject *element) {
  self->append(element);
}

//  qsizetype QList<QSSGRenderGraphObject *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGRenderGraphObject_ptr(
    const QList<QSSGRenderGraphObject *> *self) {
  return self->size();
}

//  const QSSGRenderGraphObject * &QList<QSSGRenderGraphObject
//      *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_list_at_QSSGRenderGraphObject_ptr(
    const QList<QSSGRenderGraphObject *> *self,
    long long index) {
  return self->at(index);
}

//  QList<QSSGRenderGraphObject *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGRenderGraphObject_ptr(
    QList<QSSGRenderGraphObject *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const Type QSSGRenderGraphObject::type
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject::Type ritual_get_21QSSGRenderGraphObject4type(
    QSSGRenderGraphObject *self) {
  return self->type;
}

//  reads the data member FlagT QSSGRenderGraphObject::flags
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject::FlagT ritual_get_21QSSGRenderGraphObject5flags(
    QSSGRenderGraphObject *self) {
  return self->flags;
}

//  writes the data member FlagT QSSGRenderGraphObject::flags
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderGraphObject5flags(
    QSSGRenderGraphObject *self,
    QSSGRenderGraphObject::FlagT value) {
  self->flags = value;
}

//  reads the data member qint32 QSSGRenderGraphObject::profilingId
extern "C" Q_DECL_EXPORT
qint32 ritual_get_21QSSGRenderGraphObject11profilingId(
    QSSGRenderGraphObject *self) {
  return self->profilingId;
}

//  writes the data member qint32 QSSGRenderGraphObject::profilingId
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGRenderGraphObject11profilingId(
    QSSGRenderGraphObject *self,
    qint32 value) {
  self->profilingId = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QSet<QSSGRenderGraphObject *>::QSet()
extern "C" Q_DECL_EXPORT
QSet<QSSGRenderGraphObject *> *ritual_qset_make_QSSGRenderGraphObject_ptr() {
  return new QSet<QSSGRenderGraphObject *>();
}

//  void QSet<QSSGRenderGraphObject *>::insert(const QSSGRenderGraphObject *
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_qset_add_QSSGRenderGraphObject_ptr(
    QSet<QSSGRenderGraphObject *> *self,
    QSSGRenderGraphObject *element) {
  self->insert(element);
}

//  qsizetype QSet<QSSGRenderGraphObject *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_qset_size_QSSGRenderGraphObject_ptr(
    const QSet<QSSGRenderGraphObject *> *self) {
  return self->size();
}

//  const QSSGRenderGraphObject * &QSet<QSSGRenderGraphObject
//      *>::const_iterator::operator*() const
extern "C" Q_DECL_EXPORT
QSSGRenderGraphObject *ritual_qset_at_QSSGRenderGraphObject_ptr(
    const QSet<QSSGRenderGraphObject *> *self,
    long long index) {
  return *std::next(self->cbegin(), index);
}

//  QSet<QSSGRenderGraphObject *>::~QSet()
extern "C" Q_DECL_EXPORT
void ritual_qset_drop_QSSGRenderGraphObject_ptr(
    QSet<QSSGRenderGraphObject *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderGraphObject, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderGraphObject() {
  return new QMetaType(QMetaType::fromType<QSSGRenderGraphObject>());
}

//  the QMetaType of QList<QSSGRenderGraphObject *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGRenderGraphObject_ptr() {
  return new QMetaType(QMetaType::fromType<QList<QSSGRenderGraphObject *>>());
}

//  the QMetaSequence of QList<QSSGRenderGraphObject *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGRenderGraphObject_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGRenderGraphObject *>>());
}

//  the QMetaType of QSet<QSSGRenderGraphObject *>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_qset_meta_type_QSSGRenderGraphObject_ptr() {
  return new QMetaType(QMetaType::fromType<QSet<QSSGRenderGraphObject *>>());
}

//  the QMetaSequence of QSet<QSSGRenderGraphObject *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_qset_meta_sequence_QSSGRenderGraphObject_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QSet<QSSGRenderGraphObject *>>());
}
