//  Written by dev_tooling.RitualGenerator from the records of
//  Qt3DCore/6.12.0/Qt3DCore/private/qabstractnodefactory_p.h, Qt 6.12.0.
//  Edited by hand on 2026-11-25: added by hand, instances of templates of
//  the class: 2. Kept as it is when the generator runs again.
#include <Qt3DCore/private/qt3dcore_global_p.h>
#include <Qt3DCore/Qt3DCore>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <Qt3DCore/private/qabstractnodefactory_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/QList>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/qentity.h>

//  Qt3DCore::QAbstractNodeFactory::~QAbstractNodeFactory()
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAbstractNodeFactoryD1Ev(
    Qt3DCore::QAbstractNodeFactory *self) {
  delete self;
}

//  QNode *Qt3DCore::QAbstractNodeFactory::createNode(const char *type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode *ritual_ZN8Qt3DCore20QAbstractNodeFactory10createNodeEPKc(
    Qt3DCore::QAbstractNodeFactory *self,
    const char *type) {
  return self->createNode(type);
}

//  void
//      Qt3DCore::QAbstractNodeFactory::registerNodeFactory(QAbstractNodeFact
//      ory *factory)
extern "C" Q_DECL_EXPORT
void ritual_ZN8Qt3DCore20QAbstractNodeFactory19registerNodeFactoryEPS0_(
    Qt3DCore::QAbstractNodeFactory *factory) {
  Qt3DCore::QAbstractNodeFactory::registerNodeFactory(factory);
}

//  QList<QAbstractNodeFactory *>
//      Qt3DCore::QAbstractNodeFactory::nodeFactories()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAbstractNodeFactory *> *ritual_ZN8Qt3DCore20QAbstractNodeFactory13nodeFactoriesEv() {
  return new QList<Qt3DCore::QAbstractNodeFactory *>(
      Qt3DCore::QAbstractNodeFactory::nodeFactories());
}

//  a QList<Qt3DCore::QAbstractNodeFactory *> a ritual of
//      Qt3DCore::QAbstractNodeFactory gave
extern "C" Q_DECL_EXPORT
void ritual_drop_Qt3DCore_QAbstractNodeFactory__QList_Qt3DCore_QAbstractNodeFactory(
    QList<Qt3DCore::QAbstractNodeFactory *> *self) {
  delete self;
}

//  static Qt3DCore::QNode
//      *Qt3DCore::QAbstractNodeFactory::createNode<Qt3DCore::QNode>( const
//      char *type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QNode * ritual_ZN8Qt3DCore20QAbstractNodeFactory10createNodeINS_5QNodeEEEPT_PKc(
    const char *type) {
  return Qt3DCore::QAbstractNodeFactory::createNode<Qt3DCore::QNode>(type);
}

//  static Qt3DCore::QEntity
//      *Qt3DCore::QAbstractNodeFactory::createNode<Qt3DCore::QEntity>( const
//      char *type)
extern "C" Q_DECL_EXPORT
Qt3DCore::QEntity * ritual_ZN8Qt3DCore20QAbstractNodeFactory10createNodeINS_7QEntityEEEPT_PKc(
    const char *type) {
  return Qt3DCore::QAbstractNodeFactory::createNode<Qt3DCore::QEntity>(type);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QList<Qt3DCore::QAbstractNodeFactory *>::QList()
extern "C" Q_DECL_EXPORT
QList<Qt3DCore::QAbstractNodeFactory *> *ritual_list_make_Qt3DCore__QAbstractNodeFactory_ptr() {
  return new QList<Qt3DCore::QAbstractNodeFactory *>();
}

//  void QList<Qt3DCore::QAbstractNodeFactory *>::append(const
//      Qt3DCore::QAbstractNodeFactory * &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_Qt3DCore__QAbstractNodeFactory_ptr(
    QList<Qt3DCore::QAbstractNodeFactory *> *self,
    Qt3DCore::QAbstractNodeFactory *element) {
  self->append(element);
}

//  qsizetype QList<Qt3DCore::QAbstractNodeFactory *>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_Qt3DCore__QAbstractNodeFactory_ptr(
    const QList<Qt3DCore::QAbstractNodeFactory *> *self) {
  return self->size();
}

//  const Qt3DCore::QAbstractNodeFactory *
//      &QList<Qt3DCore::QAbstractNodeFactory *>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
Qt3DCore::QAbstractNodeFactory *ritual_list_at_Qt3DCore__QAbstractNodeFactory_ptr(
    const QList<Qt3DCore::QAbstractNodeFactory *> *self,
    long long index) {
  return self->at(index);
}

//  QList<Qt3DCore::QAbstractNodeFactory *>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_Qt3DCore__QAbstractNodeFactory_ptr(
    QList<Qt3DCore::QAbstractNodeFactory *> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of Qt3DCore::QAbstractNodeFactory, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_Qt3DCore_QAbstractNodeFactory() {
  return new QMetaType(QMetaType::fromType<Qt3DCore::QAbstractNodeFactory>());
}

//  the QMetaType of QList<Qt3DCore::QAbstractNodeFactory *>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_Qt3DCore__QAbstractNodeFactory_ptr() {
  return new QMetaType(QMetaType::fromType<QList<Qt3DCore::QAbstractNodeFactory *>>());
}

//  the QMetaSequence of QList<Qt3DCore::QAbstractNodeFactory *>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_Qt3DCore__QAbstractNodeFactory_ptr() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<Qt3DCore::QAbstractNodeFactory *>>());
}
