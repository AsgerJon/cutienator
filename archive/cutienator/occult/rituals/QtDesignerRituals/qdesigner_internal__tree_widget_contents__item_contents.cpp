//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_command_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/qdesigner_command_p.h>
#include <QtDesigner/private/qdesigner_utils_p.h>
#include <QtDesigner/private/layout_p.h>
#include <QtDesigner/private/qlayout_widget_p.h>
#include <QtDesigner/private/qdesigner_widget_p.h>
#include <QtDesigner/private/qdesigner_menu_p.h>
#include <QtDesigner/private/shared_enums_p.h>
#include <QtDesigner/private/metadatabase_p.h>
#include <QtDesigner/private/formwindowbase_p.h>
#include <QtDesigner/abstractformbuilder.h>
#include <QtDesigner/abstractformwindow.h>
#include <QtDesigner/abstractformeditor.h>
#include <QtDesigner/propertysheet.h>
#include <QtDesigner/abstractactioneditor.h>
#include <QtDesigner/abstractpropertyeditor.h>
#include <QtDesigner/qextensionmanager.h>
#include <QtDesigner/container.h>
#include <QtDesigner/layoutdecoration.h>
#include <QtDesigner/abstractwidgetfactory.h>
#include <QtDesigner/abstractobjectinspector.h>
#include <QtDesigner/abstractintegration.h>
#include <QtDesigner/abstractformwindowcursor.h>
#include <QtCore/qdebug.h>
#include <QtCore/qtextstream.h>
#include <QtCore/qqueue.h>
#include <QtWidgets/qmenubar.h>
#include <QtWidgets/qstatusbar.h>
#include <QtWidgets/qtoolbar.h>
#include <QtWidgets/qtoolbox.h>
#include <QtWidgets/qstackedwidget.h>
#include <QtWidgets/qtabwidget.h>
#include <QtWidgets/qtablewidget.h>
#include <QtWidgets/qtreewidget.h>
#include <QtWidgets/qlistwidget.h>
#include <QtWidgets/qcombobox.h>
#include <QtWidgets/qsplitter.h>
#include <QtWidgets/qdockwidget.h>
#include <QtWidgets/qmainwindow.h>
#include <QtWidgets/qwizard.h>
#include <QtWidgets/qapplication.h>
#include <QtWidgets/qformlayout.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 2430, as _ZN18qdesigner_internal18TreeWidgetContents12ItemContentsC1EPK15QTreeWidgetItemb
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline TreeWidgetContents::ItemContents::ItemContents(const QTreeWidgetItem *item, bool editor) :
    ListContents(item)
{
    static const Qt::ItemFlags defaultFlags = QTreeWidgetItem().flags();

    if (editor) {
        QVariant v = item->data(0, ItemFlagsShadowRole);
        m_itemFlags = v.isValid() ? v.toInt() : -1;
    } else  {
        m_itemFlags = (item->flags() != defaultFlags) ? int(item->flags()) : -1;
    }

    for (int i = 0; i < item->childCount(); i++)
        m_children.append(ItemContents(item->child(i), editor));
}
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_command.cpp, line 2446, as _ZNK18qdesigner_internal18TreeWidgetContents12ItemContents14createTreeItemEPNS_17DesignerIconCacheEb
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline QTreeWidgetItem *TreeWidgetContents::ItemContents::createTreeItem(DesignerIconCache *iconCache, bool editor) const
{
    QTreeWidgetItem *item = ListContents::createTreeItem(iconCache);

    if (editor)
        item->setFlags(item->flags() | Qt::ItemIsEditable);

    if (m_itemFlags != -1) {
        if (editor)
            item->setData(0, ItemFlagsShadowRole, QVariant::fromValue(m_itemFlags));
        else
            item->setFlags((Qt::ItemFlags)m_itemFlags);
    }

    for (const ItemContents &ic : m_children)
        item->addChild(ic.createTreeItem(iconCache, editor));

    return item;
}
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  qdesigner_internal::TreeWidgetContents::ItemContents::ItemContents()
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents::ItemContents *ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemContentsC1Ev() {
  return new qdesigner_internal::TreeWidgetContents::ItemContents();
}

//  qdesigner_internal::TreeWidgetContents::ItemContents::ItemContents(const
//      QTreeWidgetItem *item, bool editor)
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents::ItemContents *ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemContentsC1EPK15QTreeWidgetItemb(
    const QTreeWidgetItem *item,
    bool editor) {
  return new qdesigner_internal::TreeWidgetContents::ItemContents(
      item,
      editor);
}

//  QTreeWidgetItem *qdesigner_internal::TreeWidgetContents::ItemContents::cr
//      eateTreeItem(DesignerIconCache *iconCache, bool editor) const
extern "C" Q_DECL_EXPORT
QTreeWidgetItem *ritual_ZNK18qdesigner_internal18TreeWidgetContents12ItemContents14createTreeItemEPNS_17DesignerIconCacheEb(
    const qdesigner_internal::TreeWidgetContents::ItemContents *self,
    qdesigner_internal::DesignerIconCache *iconCache,
    bool editor) {
  return self->createTreeItem(iconCache, editor);
}

//  bool operator==(const ItemContents &lhs, const ItemContents &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internaleqERKNS_18TreeWidgetContents12ItemContentsES3_(
    const qdesigner_internal::TreeWidgetContents::ItemContents *lhs,
    const qdesigner_internal::TreeWidgetContents::ItemContents *rhs) {
  return operator==(*lhs, *rhs);
}

//  bool operator!=(const ItemContents &lhs, const ItemContents &rhs)
extern "C" Q_DECL_EXPORT
bool ritual_ZN18qdesigner_internalneERKNS_18TreeWidgetContents12ItemContentsES3_(
    const qdesigner_internal::TreeWidgetContents::ItemContents *lhs,
    const qdesigner_internal::TreeWidgetContents::ItemContents *rhs) {
  return operator!=(*lhs, *rhs);
}

//  qdesigner_internal::TreeWidgetContents::ItemContents::~ItemContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemContentsD1Ev(
    qdesigner_internal::TreeWidgetContents::ItemContents *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#include <QtCore/qlist.h>

//  qdesigner_internal::TreeWidgetContents::ItemContents::ItemContents(const
//      qdesigner_internal::TreeWidgetContents::ItemContents &other)
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents::ItemContents *ritual_ZN18qdesigner_internal18TreeWidgetContents12ItemContentsC1ERKS1_(
    const qdesigner_internal::TreeWidgetContents::ItemContents *other) {
  return new qdesigner_internal::TreeWidgetContents::ItemContents(*other);
}

//  reads the data member int
//      qdesigner_internal::TreeWidgetContents::ItemContents::m_itemFlags
extern "C" Q_DECL_EXPORT
int ritual_get_18qdesigner_internal18TreeWidgetContents12ItemContents11m_itemFlags(
    qdesigner_internal::TreeWidgetContents::ItemContents *self) {
  return self->m_itemFlags;
}

//  writes the data member int
//      qdesigner_internal::TreeWidgetContents::ItemContents::m_itemFlags
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TreeWidgetContents12ItemContents11m_itemFlags(
    qdesigner_internal::TreeWidgetContents::ItemContents *self,
    int value) {
  self->m_itemFlags = value;
}

//  reads the data member QList<ItemContents>
//      qdesigner_internal::TreeWidgetContents::ItemContents::m_children
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::TreeWidgetContents::ItemContents> *ritual_get_18qdesigner_internal18TreeWidgetContents12ItemContents10m_children(
    qdesigner_internal::TreeWidgetContents::ItemContents *self) {
  return &self->m_children;
}

//  writes the data member QList<ItemContents>
//      qdesigner_internal::TreeWidgetContents::ItemContents::m_children
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal18TreeWidgetContents12ItemContents10m_children(
    qdesigner_internal::TreeWidgetContents::ItemContents *self,
    const QList<qdesigner_internal::TreeWidgetContents::ItemContents> *value) {
  self->m_children = *value;
}

//  QList<qdesigner_internal::TreeWidgetContents::ItemContents>::QList()
extern "C" Q_DECL_EXPORT
QList<qdesigner_internal::TreeWidgetContents::ItemContents> *ritual_list_make_qdesigner_internal__TreeWidgetContents__ItemContents() {
  return new QList<qdesigner_internal::TreeWidgetContents::ItemContents>();
}

//  void
//      QList<qdesigner_internal::TreeWidgetContents::ItemContents>::append(c
//      onst qdesigner_internal::TreeWidgetContents::ItemContents &value)
extern "C" Q_DECL_EXPORT
void ritual_list_add_qdesigner_internal__TreeWidgetContents__ItemContents(
    QList<qdesigner_internal::TreeWidgetContents::ItemContents> *self,
    const qdesigner_internal::TreeWidgetContents::ItemContents *element) {
  self->append(*element);
}

//  qsizetype
//      QList<qdesigner_internal::TreeWidgetContents::ItemContents>::size()
//      const
extern "C" Q_DECL_EXPORT
long long ritual_list_size_qdesigner_internal__TreeWidgetContents__ItemContents(
    const QList<qdesigner_internal::TreeWidgetContents::ItemContents> *self) {
  return self->size();
}

//  const qdesigner_internal::TreeWidgetContents::ItemContents &QList<qdesign
//      er_internal::TreeWidgetContents::ItemContents>::at(qsizetype i) const
extern "C" Q_DECL_EXPORT
qdesigner_internal::TreeWidgetContents::ItemContents *ritual_list_at_qdesigner_internal__TreeWidgetContents__ItemContents(
    const QList<qdesigner_internal::TreeWidgetContents::ItemContents> *self,
    long long index) {
  return new qdesigner_internal::TreeWidgetContents::ItemContents(self->at(index));
}

//  QList<qdesigner_internal::TreeWidgetContents::ItemContents>::~QList()
extern "C" Q_DECL_EXPORT
void ritual_list_drop_qdesigner_internal__TreeWidgetContents__ItemContents(
    QList<qdesigner_internal::TreeWidgetContents::ItemContents> *self) {
  delete self;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

//  the QMetaType of qdesigner_internal::TreeWidgetContents::ItemContents, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_qdesigner_internal_TreeWidgetContents_ItemContents() {
  return new QMetaType(QMetaType::fromType<qdesigner_internal::TreeWidgetContents::ItemContents>());
}

//  the QMetaType of
//      QList<qdesigner_internal::TreeWidgetContents::ItemContents>, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_list_meta_type_qdesigner_internal__TreeWidgetContents__ItemContents() {
  return new QMetaType(QMetaType::fromType<QList<qdesigner_internal::TreeWidgetContents::ItemContents>>());
}

//  the QMetaSequence of
//      QList<qdesigner_internal::TreeWidgetContents::ItemContents>, as
//      QMetaSequence::fromContainer gives it
extern "C" Q_DECL_EXPORT
QMetaSequence *ritual_list_meta_sequence_qdesigner_internal__TreeWidgetContents__ItemContents() {
  return new QMetaSequence(QMetaSequence::fromContainer<QList<qdesigner_internal::TreeWidgetContents::ItemContents>>());
}
