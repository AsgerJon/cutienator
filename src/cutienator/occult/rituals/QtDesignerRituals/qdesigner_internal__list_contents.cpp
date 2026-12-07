//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  qdesigner_internal::ListContents::ListContents()
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_ZN18qdesigner_internal12ListContentsC1Ev() {
  return new qdesigner_internal::ListContents();
}

//  qdesigner_internal::ListContents::ListContents(const QTreeWidgetItem
//      *item)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_ZN18qdesigner_internal12ListContentsC1EPK15QTreeWidgetItem(
    const QTreeWidgetItem *item) {
  return new qdesigner_internal::ListContents(item);
}

//  QTreeWidgetItem
//      *qdesigner_internal::ListContents::createTreeItem(DesignerIconCache
//      *iconCache) const
extern "C" Q_DECL_EXPORT
QTreeWidgetItem *ritual_ZNK18qdesigner_internal12ListContents14createTreeItemEPNS_17DesignerIconCacheE(
    const qdesigner_internal::ListContents *self,
    qdesigner_internal::DesignerIconCache *iconCache) {
  return self->createTreeItem(iconCache);
}

//  void qdesigner_internal::ListContents::createFromListWidget(const
//      QListWidget *listWidget, bool editor)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ListContents20createFromListWidgetEPK11QListWidgetb(
    qdesigner_internal::ListContents *self,
    const QListWidget *listWidget,
    bool editor) {
  self->createFromListWidget(listWidget, editor);
}

//  void qdesigner_internal::ListContents::applyToListWidget(QListWidget
//      *listWidget, DesignerIconCache *iconCache, bool editor, Qt::Alignment
//      alignmentDefault) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal12ListContents17applyToListWidgetEP11QListWidgetPNS_17DesignerIconCacheEb6QFlagsIN2Qt13AlignmentFlagEE(
    const qdesigner_internal::ListContents *self,
    QListWidget *listWidget,
    qdesigner_internal::DesignerIconCache *iconCache,
    bool editor,
    int alignmentDefault) {
  self->applyToListWidget(
      listWidget,
      iconCache,
      editor,
      QFlags<Qt::AlignmentFlag>::fromInt(alignmentDefault));
}

//  void qdesigner_internal::ListContents::createFromComboBox(const QComboBox
//      *listWidget)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ListContents18createFromComboBoxEPK9QComboBox(
    qdesigner_internal::ListContents *self,
    const QComboBox *listWidget) {
  self->createFromComboBox(listWidget);
}

//  void qdesigner_internal::ListContents::applyToComboBox(QComboBox
//      *listWidget, DesignerIconCache *iconCache) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK18qdesigner_internal12ListContents15applyToComboBoxEP9QComboBoxPNS_17DesignerIconCacheE(
    const qdesigner_internal::ListContents *self,
    QComboBox *listWidget,
    qdesigner_internal::DesignerIconCache *iconCache) {
  self->applyToComboBox(listWidget, iconCache);
}

//  bool operator==(const ListContents &lhs, const ListContents &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_12ListContentsES2_(
    const qdesigner_internal::ListContents *lhs,
    const qdesigner_internal::ListContents *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const ListContents &lhs, const ListContents &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_12ListContentsES2_(
    const qdesigner_internal::ListContents *lhs,
    const qdesigner_internal::ListContents *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::ListContents::~ListContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal12ListContentsD1Ev(
    qdesigner_internal::ListContents *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  qdesigner_internal::ListContents::ListContents(const
//      qdesigner_internal::ListContents &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::ListContents *ritual_ZN18qdesigner_internal12ListContentsC1ERKS0_(
    const qdesigner_internal::ListContents *other) {
  return new qdesigner_internal::ListContents(*other);
}

//  reads the data member QList<ItemData>
//      qdesigner_internal::ListContents::m_items
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::ItemData> *ritual_get_18qdesigner_internal12ListContents7m_items(
    qdesigner_internal::ListContents *self) {
  return &self->m_items;
}

//  writes the data member QList<ItemData>
//      qdesigner_internal::ListContents::m_items
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal12ListContents7m_items(
    qdesigner_internal::ListContents *self,
    const QList<qdesigner_internal::ItemData> *value) {
  self->m_items = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::ListContents, as QMetaType::fromType
//      gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_ListContents() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::ListContents>());
}
