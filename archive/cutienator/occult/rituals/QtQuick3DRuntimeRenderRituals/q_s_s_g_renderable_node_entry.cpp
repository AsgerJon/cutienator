//  Written by dev_tooling.RitualGenerator from the records of QtQuick3DRunti
//  meRender/6.12.0/QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h,
//  Qt 6.12.0. Changes made here are lost.
#include <QtQuick3DRuntimeRender/private/qtquick3druntimerenderglobal_p.h>
#include <QtQuick3DRuntimeRender/QtQuick3DRuntimeRender>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick3DRuntimeRender/private/qssgrenderableobjects_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  bool QSSGRenderableNodeEntry::isNull() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK23QSSGRenderableNodeEntry6isNullEv(
    const QSSGRenderableNodeEntry *self) {
  return self->isNull();
}

//  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry()
extern "C" Q_DECL_EXPORT
QSSGRenderableNodeEntry *ritual_ZN23QSSGRenderableNodeEntryC1Ev() {
  return new QSSGRenderableNodeEntry();
}

//  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(QSSGRenderNode &inNode)
extern "C" Q_DECL_EXPORT
QSSGRenderableNodeEntry *ritual_ZN23QSSGRenderableNodeEntryC1ER14QSSGRenderNode(
    QSSGRenderNode *inNode) {
  return new QSSGRenderableNodeEntry(*inNode);
}

//  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(QSSGRenderNode *inNode)
extern "C" Q_DECL_EXPORT
QSSGRenderableNodeEntry *ritual_ZN23QSSGRenderableNodeEntryC1EP14QSSGRenderNode(
    QSSGRenderNode *inNode) {
  return new QSSGRenderableNodeEntry(inNode);
}

//  QSSGRenderableNodeEntry::~QSSGRenderableNodeEntry()
extern "C" Q_DECL_EXPORT
void ritual_ZN23QSSGRenderableNodeEntryD1Ev(QSSGRenderableNodeEntry *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  QSSGRenderableNodeEntry::QSSGRenderableNodeEntry(const
//      QSSGRenderableNodeEntry &other)
extern "C" Q_DECL_EXPORT
QSSGRenderableNodeEntry *ritual_ZN23QSSGRenderableNodeEntryC1ERKS_(
    const QSSGRenderableNodeEntry *other) {
  return new QSSGRenderableNodeEntry(*other);
}

//  reads the data member QSSGRenderNode * QSSGRenderableNodeEntry::node
extern "C" Q_DECL_EXPORT
QSSGRenderNode *ritual_get_23QSSGRenderableNodeEntry4node(
    QSSGRenderableNodeEntry *self) {
  return self->node;
}

//  writes the data member QSSGRenderNode * QSSGRenderableNodeEntry::node
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderableNodeEntry4node(
    QSSGRenderableNodeEntry *self,
    QSSGRenderNode *value) {
  self->node = value;
}

//  reads the data member quint16 QSSGRenderableNodeEntry::overridden
extern "C" Q_DECL_EXPORT
quint16 ritual_get_23QSSGRenderableNodeEntry10overridden(
    QSSGRenderableNodeEntry *self) {
  return self->overridden;
}

//  writes the data member quint16 QSSGRenderableNodeEntry::overridden
extern "C" Q_DECL_EXPORT
void ritual_set_23QSSGRenderableNodeEntry10overridden(
    QSSGRenderableNodeEntry *self,
    quint16 value) {
  self->overridden = value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of QSSGRenderableNodeEntry, as QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QSSGRenderableNodeEntry() {
  return new QMetaType(QMetaType::fromType<QSSGRenderableNodeEntry>());
}
