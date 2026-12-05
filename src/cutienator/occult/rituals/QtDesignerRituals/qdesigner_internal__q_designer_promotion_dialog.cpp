//  Written by dev_tooling.RitualGenerator from the records of
//  QtDesigner/6.12.0/QtDesigner/private/qdesigner_promotiondialog_p.h, Qt
//  6.12.0. Changes made here are lost.
#include <QtCore/6.12.0/QtCore/private/qglobal_p.h>
#include <QtDesigner/QtDesigner>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/6.12.0/QtDesigner/private/qdesigner_promotiondialog_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qstring.h>
#include <QtCore/qitemselectionmodel.h>
#include <QtCore/qpoint.h>
#include <QtCore/qlist.h>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtDesigner/private/promotionmodel_p.h>
#include <QtDesigner/private/widgetdatabase_p.h>
#include <QtDesigner/abstractwidgetdatabase.h>
#include <QtDesigner/abstractpromotioninterface.h>
#include <QtDesigner/abstractformeditor.h>
#include <QtGui/qstandarditemmodel.h>
#include <QtCore/qcoreapplication.h>
#include <QtDesigner/private/qdesigner_promotiondialog_p.h>
#include <QtDesigner/private/promotionmodel_p.h>
#include <QtDesigner/private/iconloader_p.h>
#include <QtDesigner/private/widgetdatabase_p.h>
#include <QtDesigner/private/signalslotdialog_p.h>
#include <QtDesigner/abstractformeditor.h>
#include <QtDesigner/abstractformwindow.h>
#include <QtDesigner/abstractpromotioninterface.h>
#include <QtDesigner/abstractwidgetdatabase.h>
#include <QtDesigner/abstractintegration.h>
#include <QtDesigner/private/abstractdialoggui_p.h>
#include <QtWidgets/qboxlayout.h>
#include <QtWidgets/qformlayout.h>
#include <QtWidgets/qdialogbuttonbox.h>
#include <QtWidgets/qtreeview.h>
#include <QtWidgets/qheaderview.h>
#include <QtWidgets/qpushbutton.h>
#include <QtWidgets/qcombobox.h>
#include <QtWidgets/qlineedit.h>
#include <QtWidgets/qcheckbox.h>
#include <QtWidgets/qlabel.h>
#include <QtWidgets/qlayoutitem.h>
#include <QtWidgets/qmenu.h>
#include <QtGui/qaction.h>
#include <QtGui/qvalidator.h>
#include <QtCore/qitemselectionmodel.h>
#include <QtCore/qtimer.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

using namespace Qt::StringLiterals;

//  from ../qttools/src/designer/src/lib/shared/qdesigner_promotiondialog.cpp, line 279, as _ZN18qdesigner_internal24QDesignerPromotionDialog14baseClassNamesEPK27QDesignerPromotionInterface
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline const QStringList &QDesignerPromotionDialog::baseClassNames(const QDesignerPromotionInterface *promotion) {
        using WidgetDataBaseItemList = QList<QDesignerWidgetDataBaseItemInterface *>;
        static QStringList rc;
        if (rc.isEmpty()) {
            // Convert the item list into a string list.
            const WidgetDataBaseItemList dbItems =  promotion->promotionBaseClasses();
            for (auto *item : dbItems)
                rc.append(item->name());
        }
        return rc;
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/promotionmodel.cpp, line 18, as local:promotionmodel.cpp:StandardItemList
namespace {
using StandardItemList = QList<QStandardItem *>;
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/promotionmodel.cpp, line 21, as local:promotionmodel.cpp:NumColumns
namespace {
enum { ClassNameColumn, IncludeFileColumn, IncludeTypeColumn, ReferencedColumn, NumColumns };
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/promotionmodel.cpp, line 24, as local:promotionmodel.cpp:modelRow
namespace {
inline StandardItemList modelRow() {
        StandardItemList rc;
        for (int i = 0; i < NumColumns; i++) {
            rc.push_back(new QStandardItem());
        }
        return rc;
    }
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/promotionmodel.cpp, line 33, as local:promotionmodel.cpp:baseModelRow
namespace {
inline StandardItemList baseModelRow(const QDesignerWidgetDataBaseItemInterface *dbItem) {
        StandardItemList rc =  modelRow();

        rc[ClassNameColumn]->setText(dbItem->name());
        for (int i = 0; i < NumColumns; i++) {
            rc[i]->setFlags(Qt::ItemIsEnabled);
        }
        return rc;
    }
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/promotionmodel.cpp, line 44, as local:promotionmodel.cpp:promotedModelRow
namespace {
inline StandardItemList promotedModelRow(QDesignerWidgetDataBaseItemInterface *baseItem,
                                      QDesignerWidgetDataBaseItemInterface *dbItem,
                                      bool referenced)
    {
        qdesigner_internal::PromotionModel::ModelData data;
        data.baseItem = baseItem;
        data.promotedItem = dbItem;
        data.referenced = referenced;

        const QVariant userData = QVariant::fromValue(data);

        StandardItemList rc =  modelRow();
        // name
        rc[ClassNameColumn]->setText(dbItem->name());
        rc[ClassNameColumn]->setFlags(Qt::ItemIsSelectable|Qt::ItemIsEnabled|Qt::ItemIsEditable);
        rc[ClassNameColumn]->setData(userData);
        // header
        const qdesigner_internal::IncludeSpecification spec = qdesigner_internal::includeSpecification(dbItem->includeFile());
        rc[IncludeFileColumn]->setText(spec.first);
        rc[IncludeFileColumn]->setFlags(Qt::ItemIsSelectable|Qt::ItemIsEnabled|Qt::ItemIsEditable);
        rc[IncludeFileColumn]->setData(userData);
        // global include
        rc[IncludeTypeColumn]->setFlags(Qt::ItemIsSelectable|Qt::ItemIsEnabled|Qt::ItemIsEditable|Qt::ItemIsUserCheckable);
        rc[IncludeTypeColumn]->setData(userData);
        rc[IncludeTypeColumn]->setCheckState(spec.second == qdesigner_internal::IncludeGlobal ? Qt::Checked : Qt::Unchecked);
        // referenced
        rc[ReferencedColumn]->setFlags(Qt::ItemIsSelectable|Qt::ItemIsEnabled);
        rc[ClassNameColumn]->setData(userData);
        if (!referenced) {
            //: Usage of promoted widgets
            static const QString notUsed = QCoreApplication::translate("PromotionModel", "Not used");
            rc[ReferencedColumn]->setText(notUsed);
        }
        return rc;
    }
}  // namespace

//  from ../qttools/src/designer/src/lib/shared/promotionmodel.cpp, line 159, as _ZNK18qdesigner_internal14PromotionModel9modelDataERK11QModelIndex
namespace qdesigner_internal {
inline PromotionModel::ModelData PromotionModel::modelData(const QModelIndex &index) const
    {
        return index.isValid() ? modelData(itemFromIndex(index)) : ModelData();
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/promotionmodel.cpp, line 153, as _ZNK18qdesigner_internal14PromotionModel9modelDataEPK13QStandardItem
namespace qdesigner_internal {
inline PromotionModel::ModelData PromotionModel::modelData(const QStandardItem *item) const
    {
        const QVariant userData = item->data();
        return userData.canConvert<ModelData>() ? userData.value<ModelData>() : ModelData();
    }
}  // namespace qdesigner_internal

//  from ../qttools/src/designer/src/lib/shared/qdesigner_promotiondialog.cpp, line 338, as _ZNK18qdesigner_internal24QDesignerPromotionDialog14databaseItemAtERK14QItemSelectionRj
namespace qdesigner_internal {
using namespace Qt::StringLiterals;
inline QDesignerWidgetDataBaseItemInterface *QDesignerPromotionDialog::databaseItemAt(const QItemSelection &selected, unsigned &flags) const {
        flags = 0;
        const QModelIndexList indexes = selected.indexes();
        if (indexes.isEmpty())
            return nullptr;
        const PromotionModel::ModelData data = m_model->modelData(indexes.constFirst());
        QDesignerWidgetDataBaseItemInterface *dbItem = data.promotedItem;

        if (dbItem) {
            if (data.referenced)
                flags |= Referenced;
            // In choose mode, can we promote to the class?
            if (m_mode == ModeEditChooseClass &&  dbItem && dbItem->isPromoted() && dbItem->extends() ==  m_promotableWidgetClassName)
                flags |= CanPromote;

        }
        return dbItem;
    }
}  // namespace qdesigner_internal
//  -----------------------------------------------------------------------

//  const QMetaObject
//      *qdesigner_internal::QDesignerPromotionDialog::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK18qdesigner_internal24QDesignerPromotionDialog10metaObjectEv(
    const qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->metaObject();
}

//  void *qdesigner_internal::QDesignerPromotionDialog::qt_metacast(const
//      char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN18qdesigner_internal24QDesignerPromotionDialog11qt_metacastEPKc(
    qdesigner_internal::QDesignerPromotionDialog *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int qdesigner_internal::QDesignerPromotionDialog::qt_metacall(QMetaObject
//      ::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN18qdesigner_internal24QDesignerPromotionDialog11qt_metacallEN11QMetaObject4CallEiPPv(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  const QStringList
//      &qdesigner_internal::QDesignerPromotionDialog::baseClassNames(const
//      QDesignerPromotionInterface *promotion)
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZN18qdesigner_internal24QDesignerPromotionDialog14baseClassNamesEPK27QDesignerPromotionInterface(
    const QDesignerPromotionInterface *promotion) {
  return new QList<QString>(
      qdesigner_internal::QDesignerPromotionDialog::baseClassNames(
          promotion));
}

//  void qdesigner_internal::QDesignerPromotionDialog::selectedBaseClassChang
//      ed(const QString &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog24selectedBaseClassChangedERK7QString(
    qdesigner_internal::QDesignerPromotionDialog *self,
    const QString *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "selectedBaseClassChanged(const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "selectedBaseClassChanged(const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void qdesigner_internal::QDesignerPromotionDialog::slotRemove()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog10slotRemoveEv(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotRemove()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotRemove()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void qdesigner_internal::QDesignerPromotionDialog::slotAcceptPromoteTo()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog19slotAcceptPromoteToEv(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotAcceptPromoteTo()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotAcceptPromoteTo()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void
//      qdesigner_internal::QDesignerPromotionDialog::slotSelectionChanged(co
//      nst QItemSelection &a0, const QItemSelection &a1)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog20slotSelectionChangedERK14QItemSelectionS3_(
    qdesigner_internal::QDesignerPromotionDialog *self,
    const QItemSelection *a0,
    const QItemSelection *a1) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotSelectionChanged(const QItemSelection &,const QItemSelection &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotSelectionChanged(const QItemSelection &,const QItemSelection &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
      const_cast<void *>(static_cast<const void *>(a1)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void qdesigner_internal::QDesignerPromotionDialog::slotIncludeFileChanged
//      (QDesignerWidgetDataBaseItemInterface *a0, const QString
//      &includeFile)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog22slotIncludeFileChangedEP36QDesignerWidgetDataBaseItemInterfaceRK7QString(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QDesignerWidgetDataBaseItemInterface *a0,
    const QString *includeFile) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotIncludeFileChanged(QDesignerWidgetDataBaseItemInterface *,const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotIncludeFileChanged(QDesignerWidgetDataBaseItemInterface *,const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&a0)),
      const_cast<void *>(static_cast<const void *>(includeFile)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void qdesigner_internal::QDesignerPromotionDialog::slotClassNameChanged(Q
//      DesignerWidgetDataBaseItemInterface *a0, const QString &newName)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog20slotClassNameChangedEP36QDesignerWidgetDataBaseItemInterfaceRK7QString(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QDesignerWidgetDataBaseItemInterface *a0,
    const QString *newName) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotClassNameChanged(QDesignerWidgetDataBaseItemInterface *,const QString &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotClassNameChanged(QDesignerWidgetDataBaseItemInterface *,const QString &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(&a0)),
      const_cast<void *>(static_cast<const void *>(newName)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void qdesigner_internal::QDesignerPromotionDialog::slotUpdateFromWidgetDa
//      tabase()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog28slotUpdateFromWidgetDatabaseEv(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotUpdateFromWidgetDatabase()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotUpdateFromWidgetDatabase()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void qdesigner_internal::QDesignerPromotionDialog::slotTreeViewContextMen
//      u(const QPoint &a0)
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog23slotTreeViewContextMenuERK6QPoint(
    qdesigner_internal::QDesignerPromotionDialog *self,
    const QPoint *a0) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotTreeViewContextMenu(const QPoint &)").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotTreeViewContextMenu(const QPoint &)");
  void *arguments[] = {
      nullptr,
      const_cast<void *>(static_cast<const void *>(a0)),
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  void qdesigner_internal::QDesignerPromotionDialog::slotEditSignalsSlots()
extern "C" Q_DECL_EXPORT
void ritual_ZN18qdesigner_internal24QDesignerPromotionDialog20slotEditSignalsSlotsEv(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  const QObject *object = self;
  const QMetaObject *meta = object->metaObject();
  for (const QMetaObject *up = meta; up; up = up->superClass()) {
    if (!qstrcmp(up->className(), "qdesigner_internal::QDesignerPromotionDialog")) {
      meta = up;
      break;
    }
  }
  const int index = meta->indexOfMethod(
      QMetaObject::normalizedSignature(
          "slotEditSignalsSlots()").constData());
  if (index < 0)
    qFatal("cutienator: the meta-object of %s has no %s",
           meta->className(), "slotEditSignalsSlots()");
  void *arguments[] = {
      nullptr,
  };
  static_cast<QObject *>(self)->qt_metacall(
      QMetaObject::InvokeMetaMethod, index, arguments);
}

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

//  reads the data member const Mode
//      qdesigner_internal::QDesignerPromotionDialog::m_mode
extern "C" Q_DECL_EXPORT
qdesigner_internal::QDesignerPromotionDialog::Mode ritual_get_18qdesigner_internal24QDesignerPromotionDialog6m_mode(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_mode;
}

//  reads the data member const QString
//      qdesigner_internal::QDesignerPromotionDialog::m_promotableWidgetClass
//      Name
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal24QDesignerPromotionDialog27m_promotableWidgetClassName(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return new QString(self->m_promotableWidgetClassName);
}

//  reads the data member QDesignerFormEditorInterface *
//      qdesigner_internal::QDesignerPromotionDialog::m_core
extern "C" Q_DECL_EXPORT
QDesignerFormEditorInterface *ritual_get_18qdesigner_internal24QDesignerPromotionDialog6m_core(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_core;
}

//  writes the data member QDesignerFormEditorInterface *
//      qdesigner_internal::QDesignerPromotionDialog::m_core
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog6m_core(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QDesignerFormEditorInterface *value) {
  self->m_core = value;
}

//  reads the data member QString *
//      qdesigner_internal::QDesignerPromotionDialog::m_promoteTo
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal24QDesignerPromotionDialog11m_promoteTo(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_promoteTo;
}

//  writes the data member QString *
//      qdesigner_internal::QDesignerPromotionDialog::m_promoteTo
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog11m_promoteTo(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QString *value) {
  self->m_promoteTo = value;
}

//  reads the data member QDesignerPromotionInterface *
//      qdesigner_internal::QDesignerPromotionDialog::m_promotion
extern "C" Q_DECL_EXPORT
QDesignerPromotionInterface *ritual_get_18qdesigner_internal24QDesignerPromotionDialog11m_promotion(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_promotion;
}

//  writes the data member QDesignerPromotionInterface *
//      qdesigner_internal::QDesignerPromotionDialog::m_promotion
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog11m_promotion(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QDesignerPromotionInterface *value) {
  self->m_promotion = value;
}

//  reads the data member PromotionModel *
//      qdesigner_internal::QDesignerPromotionDialog::m_model
extern "C" Q_DECL_EXPORT
qdesigner_internal::PromotionModel *ritual_get_18qdesigner_internal24QDesignerPromotionDialog7m_model(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_model;
}

//  writes the data member PromotionModel *
//      qdesigner_internal::QDesignerPromotionDialog::m_model
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog7m_model(
    qdesigner_internal::QDesignerPromotionDialog *self,
    qdesigner_internal::PromotionModel *value) {
  self->m_model = value;
}

//  reads the data member QTreeView *
//      qdesigner_internal::QDesignerPromotionDialog::m_treeView
extern "C" Q_DECL_EXPORT
QTreeView *ritual_get_18qdesigner_internal24QDesignerPromotionDialog10m_treeView(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_treeView;
}

//  writes the data member QTreeView *
//      qdesigner_internal::QDesignerPromotionDialog::m_treeView
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog10m_treeView(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QTreeView *value) {
  self->m_treeView = value;
}

//  reads the data member QDialogButtonBox *
//      qdesigner_internal::QDesignerPromotionDialog::m_buttonBox
extern "C" Q_DECL_EXPORT
QDialogButtonBox *ritual_get_18qdesigner_internal24QDesignerPromotionDialog11m_buttonBox(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_buttonBox;
}

//  writes the data member QDialogButtonBox *
//      qdesigner_internal::QDesignerPromotionDialog::m_buttonBox
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog11m_buttonBox(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QDialogButtonBox *value) {
  self->m_buttonBox = value;
}

//  reads the data member QPushButton *
//      qdesigner_internal::QDesignerPromotionDialog::m_removeButton
extern "C" Q_DECL_EXPORT
QPushButton *ritual_get_18qdesigner_internal24QDesignerPromotionDialog14m_removeButton(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return self->m_removeButton;
}

//  writes the data member QPushButton *
//      qdesigner_internal::QDesignerPromotionDialog::m_removeButton
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog14m_removeButton(
    qdesigner_internal::QDesignerPromotionDialog *self,
    QPushButton *value) {
  self->m_removeButton = value;
}

//  reads the data member QString
//      qdesigner_internal::QDesignerPromotionDialog::m_lastSelectedBaseClass
extern "C" Q_DECL_EXPORT
QString *ritual_get_18qdesigner_internal24QDesignerPromotionDialog23m_lastSelectedBaseClass(
    qdesigner_internal::QDesignerPromotionDialog *self) {
  return new QString(self->m_lastSelectedBaseClass);
}

//  writes the data member QString
//      qdesigner_internal::QDesignerPromotionDialog::m_lastSelectedBaseClass
extern "C" Q_DECL_EXPORT
void ritual_set_18qdesigner_internal24QDesignerPromotionDialog23m_lastSelectedBaseClass(
    qdesigner_internal::QDesignerPromotionDialog *self,
    const QString *value) {
  self->m_lastSelectedBaseClass = *value;
}

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

//  QDesignerWidgetDataBaseItemInterface
//      *qdesigner_internal::QDesignerPromotionDialog::databaseItemAt(const
//      QItemSelection &a0, unsigned int &flags) const
extern "C" Q_DECL_EXPORT
QDesignerWidgetDataBaseItemInterface *ritual_ZNK18qdesigner_internal24QDesignerPromotionDialog14databaseItemAtERK14QItemSelectionRj(
    const qdesigner_internal::QDesignerPromotionDialog *self,
    const QItemSelection *a0,
    unsigned int *flags) {
  return self->databaseItemAt(*a0, *flags);
}
