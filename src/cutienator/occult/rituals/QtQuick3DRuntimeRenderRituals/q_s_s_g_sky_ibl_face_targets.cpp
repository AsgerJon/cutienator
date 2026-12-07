//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanag
//  er_p.h, Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderskymaterialmanager_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  QSSGSkyIblFaceTargets::~QSSGSkyIblFaceTargets()
extern "C" Q_DECL_EXPORT
void ritual_ZN21QSSGSkyIblFaceTargetsD1Ev(QSSGSkyIblFaceTargets *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets()
extern "C" Q_DECL_EXPORT
QSSGSkyIblFaceTargets *ritual_ZN21QSSGSkyIblFaceTargetsC1Ev() {
  return new QSSGSkyIblFaceTargets();
}

//  QSSGSkyIblFaceTargets::QSSGSkyIblFaceTargets(const QSSGSkyIblFaceTargets
//      &other)
extern "C" Q_DECL_EXPORT
QSSGSkyIblFaceTargets *ritual_ZN21QSSGSkyIblFaceTargetsC1ERKS_(
    const QSSGSkyIblFaceTargets *other) {
  return new QSSGSkyIblFaceTargets(*other);
}

//  reads the data member QRhiRenderPassDescriptor *
//      QSSGSkyIblFaceTargets::renderPassDesc
extern "C" Q_DECL_EXPORT
QRhiRenderPassDescriptor *ritual_get_21QSSGSkyIblFaceTargets14renderPassDesc(
    QSSGSkyIblFaceTargets *self) {
  return self->renderPassDesc;
}

//  writes the data member QRhiRenderPassDescriptor *
//      QSSGSkyIblFaceTargets::renderPassDesc
extern "C" Q_DECL_EXPORT
void ritual_set_21QSSGSkyIblFaceTargets14renderPassDesc(
    QSSGSkyIblFaceTargets *self,
    QRhiRenderPassDescriptor *value) {
  self->renderPassDesc = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QList<QSSGSkyIblFaceTargets>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGSkyIblFaceTargets> *ritual_list_make_QSSGSkyIblFaceTargets() {
  return new QList<QSSGSkyIblFaceTargets>();
}

//  void QList<QSSGSkyIblFaceTargets>::append(const QSSGSkyIblFaceTargets
//      &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_QSSGSkyIblFaceTargets(
    QList<QSSGSkyIblFaceTargets> *self,
    const QSSGSkyIblFaceTargets *element) {
  self->append(*element);
}

//  qsizetype QList<QSSGSkyIblFaceTargets>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_QSSGSkyIblFaceTargets(
    const QList<QSSGSkyIblFaceTargets> *self) {
  return self->size();
}

//  const QSSGSkyIblFaceTargets &QList<QSSGSkyIblFaceTargets>::at(qsizetype
//      i) const
extern "C" Q_DECL_EXPORT
QSSGSkyIblFaceTargets *ritual_list_at_QSSGSkyIblFaceTargets(
    const QList<QSSGSkyIblFaceTargets> *self,
    long long index) {
  return new QSSGSkyIblFaceTargets(self->at(index));
}

//  QList<QSSGSkyIblFaceTargets>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_QSSGSkyIblFaceTargets(
    QList<QSSGSkyIblFaceTargets> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGSkyIblFaceTargets, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGSkyIblFaceTargets() {
  return new QMetaType(QMetaType::fromType<QSSGSkyIblFaceTargets>());
}

//  the QMetaType of QList<QSSGSkyIblFaceTargets>, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_QSSGSkyIblFaceTargets() {
  return new QMetaType(QMetaType::fromType<QList<QSSGSkyIblFaceTargets>>());
}

//  the QMetaSequence of QList<QSSGSkyIblFaceTargets>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_QSSGSkyIblFaceTargets() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<QSSGSkyIblFaceTargets>>());
}
