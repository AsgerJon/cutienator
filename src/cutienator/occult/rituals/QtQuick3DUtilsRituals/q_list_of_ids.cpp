//  Written by hand on 2026-12-07, whole: the rituals of Qt's lists of the
//  ids of QtQuick3D, 'QList<QSSGNodeId>' (Qt's 'QSSGNodeIdList') and
//  'QList<QSSGResourceId>' (Qt's 'QSSGModelHelpers::MaterialList'). Qt
//  declares the two enums in 'qssgrenderbasetypes.h' and in no class, so no
//  ritual file of a class holds the rituals of their lists, as the ritual
//  file of QLocale holds those of 'QList<QLocale::Country>'. An id crosses
//  as its number, the 64 bits of the enum. The cute classes of the two lists
//  are completed by 'QSSGFrameData._createNodeIdList' and
//  'QSSGModelHelpers._createResourceIdList' of QtQuick3DRuntimeRender, whose
//  functions give and take these lists. Edited by hand on 2026-12-13 (the
//  ledger's P61): the line reading Qt's private header
//  <QtQuick3DUtils/private/qtquick3dutilsglobal_p.h> taken out, as nothing
//  here needs it: the file compiles and links without it. Kept as it is when
//  the generator runs again.
#include <QtQuick3DUtils/QtQuick3DUtils>
#include <QtQuick3DUtils/ssg/qssgrenderbasetypes.h>
#include <QtCore/qlist.h>

//  QList<QSSGNodeId>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGNodeId> *ritual_cute_node_id_list_make() {
  return new QList<QSSGNodeId>();
}

//  void QList<QSSGNodeId>::append(const QSSGNodeId &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_node_id_list_add(
    QList<QSSGNodeId> *self,
    unsigned long long element) {
  self->append(static_cast<QSSGNodeId>(element));
}

//  qsizetype QList<QSSGNodeId>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_node_id_list_size(const QList<QSSGNodeId> *self) {
  return self->size();
}

//  const QSSGNodeId &QList<QSSGNodeId>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_node_id_list_at(
    const QList<QSSGNodeId> *self,
    long long index) {
  return static_cast<unsigned long long>(self->at(index));
}

//  QList<QSSGNodeId>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_node_id_list_drop(QList<QSSGNodeId> *self) {
  delete self;
}

//  QList<QSSGResourceId>::QList()
extern "C" Q_DECL_EXPORT
QList<QSSGResourceId> *ritual_cute_resource_id_list_make() {
  return new QList<QSSGResourceId>();
}

//  void QList<QSSGResourceId>::append(const QSSGResourceId &value)
extern "C" Q_DECL_EXPORT
void ritual_cute_resource_id_list_add(
    QList<QSSGResourceId> *self,
    unsigned long long element) {
  self->append(static_cast<QSSGResourceId>(element));
}

//  qsizetype QList<QSSGResourceId>::size() const
extern "C" Q_DECL_EXPORT
long long ritual_cute_resource_id_list_size(
    const QList<QSSGResourceId> *self) {
  return self->size();
}

//  const QSSGResourceId &QList<QSSGResourceId>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
unsigned long long ritual_cute_resource_id_list_at(
    const QList<QSSGResourceId> *self,
    long long index) {
  return static_cast<unsigned long long>(self->at(index));
}

//  QList<QSSGResourceId>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_cute_resource_id_list_drop(QList<QSSGResourceId> *self) {
  delete self;
}
