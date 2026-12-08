//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  void qdesigner_internal::TreeWidgetContents::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TreeWidgetContents5clearEv(
    qdesigner_internal::TreeWidgetContents *self) {
  self->clear();
}

//  void qdesigner_internal::TreeWidgetContents::fromTreeWidget(const
//      QTreeWidget *treeWidget, bool editor)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TreeWidgetContents14fromTreeWidgetEPK11QTreeWidgetb(
    qdesigner_internal::TreeWidgetContents *self,
    const QTreeWidget *treeWidget,
    bool editor) {
  self->fromTreeWidget(treeWidget, editor);
}

//  void
//      qdesigner_internal::TreeWidgetContents::applyToTreeWidget(QTreeWidget
//      *treeWidget, DesignerIconCache *iconCache, bool editor) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal18TreeWidgetContents17applyToTreeWidgetEP11QTreeWidgetPNS_17DesignerIconCacheEb(
    const qdesigner_internal::TreeWidgetContents *self,
    QTreeWidget *treeWidget,
    qdesigner_internal::DesignerIconCache *iconCache,
    bool editor) {
  self->applyToTreeWidget(treeWidget, iconCache, editor);
}

//  bool operator==(const TreeWidgetContents &lhs, const TreeWidgetContents
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_18TreeWidgetContentsES2_(
    const qdesigner_internal::TreeWidgetContents *lhs,
    const qdesigner_internal::TreeWidgetContents *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const TreeWidgetContents &lhs, const TreeWidgetContents
//      &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_18TreeWidgetContentsES2_(
    const qdesigner_internal::TreeWidgetContents *lhs,
    const qdesigner_internal::TreeWidgetContents *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::TreeWidgetContents::~TreeWidgetContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TreeWidgetContentsD1Ev(
    qdesigner_internal::TreeWidgetContents *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  qdesigner_internal::TreeWidgetContents::TreeWidgetContents()
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents *ritual_ZN18qdesigner_internal18TreeWidgetContentsC1Ev() {
  return new qdesigner_internal::TreeWidgetContents();
}

//  qdesigner_internal::TreeWidgetContents::TreeWidgetContents(const
//      qdesigner_internal::TreeWidgetContents &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents *ritual_ZN18qdesigner_internal18TreeWidgetContentsC1ERKS0_(
    const qdesigner_internal::TreeWidgetContents *other) {
  return new qdesigner_internal::TreeWidgetContents(*other);
}

//  reads the data member ListContents
//      qdesigner_internal::TreeWidgetContents::m_headerItem
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_get_18qdesigner_internal18TreeWidgetContents12m_headerItem(
    qdesigner_internal::TreeWidgetContents *self) {
  return &self->m_headerItem;
}

//  writes the data member ListContents
//      qdesigner_internal::TreeWidgetContents::m_headerItem
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TreeWidgetContents12m_headerItem(
    qdesigner_internal::TreeWidgetContents *self,
    const qdesigner_internal::ListContents *value) {
  self->m_headerItem = *value;
}

//  reads the data member QList<ItemContents>
//      qdesigner_internal::TreeWidgetContents::m_rootItems
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::TreeWidgetContents::ItemContents> *ritual_get_18qdesigner_internal18TreeWidgetContents11m_rootItems(
    qdesigner_internal::TreeWidgetContents *self) {
  return &self->m_rootItems;
}

//  writes the data member QList<ItemContents>
//      qdesigner_internal::TreeWidgetContents::m_rootItems
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TreeWidgetContents11m_rootItems(
    qdesigner_internal::TreeWidgetContents *self,
    const QList<qdesigner_internal::TreeWidgetContents::ItemContents> *value) {
  self->m_rootItems = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::TreeWidgetContents, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_TreeWidgetContents() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::TreeWidgetContents>());
}
