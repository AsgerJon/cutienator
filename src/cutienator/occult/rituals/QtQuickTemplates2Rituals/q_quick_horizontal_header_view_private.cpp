//  Written by dev_tooling.RitualGenerator from the records of QtQuickTemplat
//  es2/6.12.0/QtQuickTemplates2/private/qquickheaderview_p_p.h, Qt 6.12.0.
//  Changes made here are lost.
#include <QtQuick/6.12.0/QtQuick/private/qtquickglobal_p.h>
#include <QtGui/qtguiglobal.h>
#include <QtQuickTemplates2/qtquicktemplates2exports.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#if QT_CONFIG(quick_tableview)
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qtquicktemplates2global_p.h>
#include <QtQuickTemplates2/QtQuickTemplates2>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickheaderview_p.h>
#include <QtQuickTemplates2/6.12.0/QtQuickTemplates2/private/qquickheaderview_p_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qvariant.h>
#include <QtQmlModels/QtQmlModels>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQmlModels/6.12.0/QtQmlModels/private/qqmlchangeset_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#include <QtCore/qsize.h>
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/6.12.0/QtQuick/private/qquickitemchangelistener_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <cstring>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuickTemplates2/private/qquickheaderview_p_p.h>
#include <algorithm>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER

//  Qt's own code, from here to the line of dashes: taken from
//  Qt's source, because Qt's library carries it under no name.
//  Copyright (C) The Qt Company Ltd. It stays under the license
//  of each file it comes from, as its own SPDX line has it:
//    LicenseRef-Qt-Commercial OR LGPL-3.0-only OR GPL-2.0-only OR
//      GPL-3.0-only
//  Each function is as Qt wrote it, with the word
//  'inline' put before it where Qt did not write it.

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 84, as local:qquickheaderview.cpp:kRequiredProperty_headerView
static const char *kRequiredProperty_headerView = "headerView";

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 85, as local:qquickheaderview.cpp:kRequiredProperty_model
static const char *kRequiredProperty_model = "model";

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 121, as _ZN27QQuickHeaderViewBasePrivate12setModelImplERK8QVariant
inline void QQuickHeaderViewBasePrivate::setModelImpl(const QVariant &newModel)
{
    m_modelExplicitlySet = newModel.isValid();

    auto asTableModel = [](QAbstractItemModel *model) -> QAbstractItemModel* {
        if (qobject_cast<QAbstractTableModel *>(model))
            return model;

        // Since QQmlTableModel is not derived from QAbstractTableModel (QATM),
        // we have to check for this model separately. We want it to behave like
        // QATM to keep existing code working. This model is in the Labs module,
        // and we cannot link to it to make a qobject_cast. Therefore, we are checking
        // the class name.
        // TODO: When QQmlTableModel leaves Labs, change to qobject_cast?
        if (model && QByteArrayView(model->metaObject()->className()) == "QQmlTableModel")
            return model;
        return nullptr;
    };

    if (auto qabstracttablemodel = asTableModel(qaim(newModel))) {
        if (qabstracttablemodel != m_headerDataProxyModel.sourceModel()) {
            m_headerDataProxyModel.setSourceModel(qabstracttablemodel);
            assignedModel = QVariant::fromValue(std::addressof(m_headerDataProxyModel));
            scheduleRebuildTable(QQuickTableViewPrivate::RebuildOption::All);
            emit q_func()->modelChanged();
        }
        return;
    }

    m_headerDataProxyModel.setSourceModel(nullptr);
    QQuickTableViewPrivate::setModelImpl(newModel);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 185, as _ZN27QQuickHeaderViewBasePrivate12syncSyncViewEv
inline void QQuickHeaderViewBasePrivate::syncSyncView()
{
    if (assignedSyncDirection != orientation()) {
        qmlWarning(q_func()) << "Setting syncDirection other than Qt::"
                             << QVariant::fromValue(orientation()).toString()
                             << " is invalid.";
        assignedSyncDirection = orientation();
    }
    QQuickTableViewPrivate::syncSyncView();
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 284, as _ZN27QQuickHeaderViewBasePrivate14setOrientationEN2Qt11OrientationE
inline void QQuickHeaderViewBasePrivate::setOrientation(Qt::Orientation orientation)
{
    if (QQuickHeaderViewBasePrivate::orientation() == orientation)
        return;
    m_headerDataProxyModel.setOrientation(orientation);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 206, as _ZN27QQuickHeaderViewBasePrivate16initItemCallbackEiP7QObject
inline void QQuickHeaderViewBasePrivate::initItemCallback(int modelIndex, QObject *object)
{
    Q_Q(QQuickHeaderViewBase);

    QQuickTableViewPrivate::initItemCallback(modelIndex, object);

    auto item = qobject_cast<QQuickItem *>(object);
    if (!item)
        return;

    QQmlDelegateModelItem *modelItem = tableModel->getModelItem(modelIndex);

    setRequiredProperty(kRequiredProperty_headerView, QVariant::fromValue(q),
                        modelIndex, item, true);
    setRequiredProperty(kRequiredProperty_model, QVariant::fromValue(modelItem->modelObject()),
                        modelIndex, item, true);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 196, as _ZN27QQuickHeaderViewBasePrivate20selectionSourceModelEv
inline QAbstractItemModel *QQuickHeaderViewBasePrivate::selectionSourceModel()
{
    // Our proxy model shares no common model items with HeaderView.model. So
    // selections done in HeaderView cannot be represented in an ItemSelectionModel
    // that is shared with the syncView (and for the same reason, the mapping functions
    // modelIndex(cell) and cellAtIndex(index) have not been overridden either).
    // Instead, we set the internal proxy model as selection source model.
    return &m_headerDataProxyModel;
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 154, as _ZN27QQuickHeaderViewBasePrivate9syncModelEv
inline void QQuickHeaderViewBasePrivate::syncModel()
{
    if (!m_modelExplicitlySet && assignedSyncView) {
        // When no model has been explicitly set, but we have a syncView, we
        // should use the headerData() from the syncView's model as model.
        // If the model is not a QAbstractItemModel, or if it doesn't contain
        // any header data, header view will be empty.
        auto syncView_d = QQuickTableViewPrivate::get(assignedSyncView);
        auto syncViewModelAsQaim = qaim(syncView_d->assignedModel);
        if (syncViewModelAsQaim != m_headerDataProxyModel.sourceModel()) {
            m_headerDataProxyModel.setSourceModel(syncViewModelAsQaim); // can be nullptr
            assignedModel = QVariant::fromValue(std::addressof(m_headerDataProxyModel));
            emit q_func()->modelChanged();
        }
    }

    QQuickTableViewPrivate::syncModel();

    // For models that are just a list or a number, and especially not a
    // table, we transpose the view when the orientation is horizontal.
    // The model (list) will then be laid out horizontally rather than
    // vertically, which is otherwise the default.
    isTransposed = false;
    const auto aim = model->abstractItemModel();
    if (orientation() == Qt::Horizontal)
        isTransposed = !aim || aim->columnCount() == 1;

    if (m_textRole.isEmpty() && aim)
        m_textRole = QLatin1String("display");
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 87, as _ZN27QQuickHeaderViewBasePrivateC2Ev
inline QQuickHeaderViewBasePrivate::QQuickHeaderViewBasePrivate()
    : QQuickTableViewPrivate()
{
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 92, as _ZN27QQuickHeaderViewBasePrivateD2Ev
inline QQuickHeaderViewBasePrivate::~QQuickHeaderViewBasePrivate()
{
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 234, as _ZNK27QQuickHeaderViewBasePrivate14visualRowIndexEi
inline int QQuickHeaderViewBasePrivate::visualRowIndex(const int logicalIndex) const
{
    return (m_headerDataProxyModel.orientation() == Qt::Horizontal) ? logicalIndex : QQuickTableViewPrivate::visualRowIndex(logicalIndex);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 224, as _ZNK27QQuickHeaderViewBasePrivate15logicalRowIndexEi
inline int QQuickHeaderViewBasePrivate::logicalRowIndex(const int visualIndex) const
{
    return (m_headerDataProxyModel.orientation() == Qt::Horizontal) ? visualIndex : QQuickTableViewPrivate::logicalRowIndex(visualIndex);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 239, as _ZNK27QQuickHeaderViewBasePrivate17visualColumnIndexEi
inline int QQuickHeaderViewBasePrivate::visualColumnIndex(const int logicalIndex) const
{
    return (m_headerDataProxyModel.orientation() == Qt::Vertical) ? logicalIndex : QQuickTableViewPrivate::visualColumnIndex(logicalIndex);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 229, as _ZNK27QQuickHeaderViewBasePrivate18logicalColumnIndexEi
inline int QQuickHeaderViewBasePrivate::logicalColumnIndex(const int visualIndex) const
{
    return (m_headerDataProxyModel.orientation() == Qt::Vertical) ? visualIndex : QQuickTableViewPrivate::logicalColumnIndex(visualIndex);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 110, as _ZNK27QQuickHeaderViewBasePrivate9modelImplEv
inline QVariant QQuickHeaderViewBasePrivate::modelImpl() const
{
    // modelImpl is supposed to return the actual model that is
    // is used (that is, the proxy model), and not the source model.
    if (m_headerDataProxyModel.sourceModel())
        return QVariant::fromValue(&m_headerDataProxyModel);

    // If we're not using the proxy model, use the assigned model
    return QQuickTableViewPrivate::modelImpl();
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 397, as _ZN21QHeaderDataProxyModel14setOrientationEN2Qt11OrientationE
inline void QHeaderDataProxyModel::setOrientation(Qt::Orientation o)
{
    if (o == m_orientation)
        return;
    beginResetModel();
    m_orientation = o;
    endResetModel();
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 406, as _ZNK21QHeaderDataProxyModel11orientationEv
inline Qt::Orientation QHeaderDataProxyModel::orientation() const
{
    return m_orientation;
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 279, as _ZNK27QQuickHeaderViewBasePrivate11orientationEv
inline Qt::Orientation QQuickHeaderViewBasePrivate::orientation() const
{
    return m_headerDataProxyModel.orientation();
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 549, as _ZN33QQuickHorizontalHeaderViewPrivateC1Ev
inline QQuickHorizontalHeaderViewPrivate::QQuickHorizontalHeaderViewPrivate()
{
    setOrientation(Qt::Horizontal);
}

//  from ../qtdeclarative/src/quicktemplates/qquickheaderview.cpp, line 554, as _ZN33QQuickHorizontalHeaderViewPrivateD1Ev
inline QQuickHorizontalHeaderViewPrivate::~QQuickHorizontalHeaderViewPrivate() = default;
//  -----------------------------------------------------------------------

//  A QQuickHorizontalHeaderViewPrivate that Python can take functions over in. Every QQuickHorizontalHeaderViewPrivate
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
typedef const QVariant * (*CuteQQuickHorizontalHeaderViewPrivateCall0)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall1)(const void *, const QVariant *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall2)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall3)(const void *, int *);
typedef void * (*CuteQQuickHorizontalHeaderViewPrivateCall4)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall5)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall6)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall7)(const void *, QQuickFlickablePrivate::AxisData *, qreal, qreal, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall8)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall9)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall10)(const void *, int, QObject *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall11)(const void *, const QQmlChangeSet *, bool, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall12)(const void *, int, QObject *, bool, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall13)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall14)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall15)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall16)(const void *, int *);
typedef void * (*CuteQQuickHorizontalHeaderViewPrivateCall17)(const void *, int *);
typedef bool (*CuteQQuickHorizontalHeaderViewPrivateCall18)(const void *, int *);
typedef bool (*CuteQQuickHorizontalHeaderViewPrivateCall19)(const void *, const QPointF *, int, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall20)(const void *, const QPointF *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall21)(const void *, const QPointF *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall22)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall23)(const void *, int *);
typedef const QRectF * (*CuteQQuickHorizontalHeaderViewPrivateCall24)(const void *, int *);
typedef const QSizeF * (*CuteQQuickHorizontalHeaderViewPrivateCall25)(const void *, const QPointF *, const QSizeF *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall26)(const void *, const QRect *, const QRect *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall27)(const void *, QQuickItem *, const QQuickGeometryChange *, const QRectF *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall28)(const void *, QQuickPointerHandler *, int *);
typedef bool (*CuteQQuickHorizontalHeaderViewPrivateCall29)(const void *, const QPointerEvent *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall30)(const void *, QQuickPointerHandler *, int *);
typedef void * (*CuteQQuickHorizontalHeaderViewPrivateCall31)(const void *, const QMetaObject *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall32)(const void *, QQuickItem *, bool, int *);
typedef bool (*CuteQQuickHorizontalHeaderViewPrivateCall33)(const void *, int, int *);
typedef qreal (*CuteQQuickHorizontalHeaderViewPrivateCall34)(const void *, int *);
typedef qreal (*CuteQQuickHorizontalHeaderViewPrivateCall35)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall36)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall37)(const void *, int *);
#if QT_CONFIG(accessibility)
typedef int (*CuteQQuickHorizontalHeaderViewPrivateCall38)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
typedef bool (*CuteQQuickHorizontalHeaderViewPrivateCall39)(const void *, QQuickItem *, int *);
typedef bool (*CuteQQuickHorizontalHeaderViewPrivateCall40)(const void *, QPointerEvent *, bool, int *);
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef bool (*CuteQQuickHorizontalHeaderViewPrivateCall41)(const void *, QContextMenuEvent *, int *);
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall42)(const void *, bool, int *);
typedef void * (*CuteQQuickHorizontalHeaderViewPrivateCall43)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall44)(const void *, int *);
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall45)(const void *, int, int *);
#if !defined(QT_NO_DEBUG_STREAM)
typedef void (*CuteQQuickHorizontalHeaderViewPrivateCall46)(const void *, QDebug *, int *);
#endif  // !defined(QT_NO_DEBUG_STREAM)
class CuteQQuickHorizontalHeaderViewPrivate : public QQuickHorizontalHeaderViewPrivate {
public:
  using QQuickHorizontalHeaderViewPrivate::QQuickHorizontalHeaderViewPrivate;
  void *taken[47] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK22QQuickTableViewPrivate9modelImplEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12setModelImplERK8QVariant")) {
      taken[1] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate9syncModelEv")) {
      taken[2] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12syncSyncViewEv")) {
      taken[3] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate20selectionSourceModelEv")) {
      taken[4] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate16initItemCallbackEiP7QObject")) {
      taken[5] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12updatePolishEv")) {
      taken[6] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickFlickablePrivate5fixupERNS_8AxisDataEdd")) {
      taken[7] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate19itemCreatedCallbackEiP7QObject")) {
      taken[8] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate18itemPooledCallbackEiP7QObject")) {
      taken[9] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate18itemReusedCallbackEiP7QObject")) {
      taken[10] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12modelUpdatedERK13QQmlChangeSetb")) {
      taken[11] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate20updateItemPropertiesEiP7QObjectb")) {
      taken[12] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate22syncWithPendingChangesEv")) {
      taken[13] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate12syncDelegateEv")) {
      taken[14] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate23syncDelegateModelAccessEv")) {
      taken[15] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate16syncPositionViewEv")) {
      taken[16] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickSelectable29selectionPointerHandlerTargetEv")) {
      taken[17] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickSelectable12hasSelectionEv")) {
      taken[18] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable14startSelectionERK7QPointF6QFlagsIN2Qt16KeyboardModifierEE")) {
      taken[19] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable20setSelectionStartPosERK7QPointF")) {
      taken[20] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable18setSelectionEndPosERK7QPointF")) {
      taken[21] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable14clearSelectionEv")) {
      taken[22] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable18normalizeSelectionEv")) {
      taken[23] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QQuickSelectable18selectionRectangleEv")) {
      taken[24] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN16QQuickSelectable18scrollTowardsPointERK7QPointFRK6QSizeF")) {
      taken[25] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickTableViewPrivate15updateSelectionERK5QRectS2_")) {
      taken[26] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickFlickablePrivate19itemGeometryChangedEP10QQuickItem20QQuickGeometryChangeRK6QRectF")) {
      taken[27] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate17addPointerHandlerEP20QQuickPointerHandler")) {
      taken[28] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN22QQuickFlickablePrivate17wantsPointerEventEPK13QPointerEvent")) {
      taken[29] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20removePointerHandlerEP20QQuickPointerHandler")) {
      taken[30] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate33attachedPropertyPropagator_parentEPK11QMetaObject")) {
      taken[31] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate25registerAsContainmentMaskEP10QQuickItemb")) {
      taken[32] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate24setLastFocusChangeReasonEN2Qt11FocusReasonE")) {
      taken[33] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate16getImplicitWidthEv")) {
      taken[34] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate17getImplicitHeightEv")) {
      taken[35] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate20implicitWidthChangedEv")) {
      taken[36] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate21implicitHeightChangedEv")) {
      taken[37] = call;
      return true;
    }
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate14accessibleRoleEv")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate16transformChangedEP10QQuickItem")) {
      taken[39] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate18handlePointerEventEP13QPointerEventb")) {
      taken[40] = call;
      return true;
    }
#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate22handleContextMenuEventEP17QContextMenuEvent")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate10setVisibleEb")) {
      taken[42] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate19createTransformNodeEv")) {
      taken[43] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN17QQuickItemPrivate12mirrorChangeEv")) {
      taken[44] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK17QQuickItemPrivate12dumpItemTreeEi")) {
      taken[45] = call;
      return true;
    }
#if !defined(QT_NO_DEBUG_STREAM)
    if (!std::strcmp(key, "_ZNK14QObjectPrivate18writeToDebugStreamER6QDebug")) {
      taken[46] = call;
      return true;
    }
#endif  // !defined(QT_NO_DEBUG_STREAM)
    return false;
  }

  //  QVariant QQuickHeaderViewBasePrivate::modelImpl() const
  QVariant modelImpl() const override {
    if (taken[0]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall0 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall0>(taken[0]);
      const QVariant * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickHeaderViewBasePrivate::modelImpl();
  }

  //  void QQuickHeaderViewBasePrivate::setModelImpl(const QVariant
  //      &newModel)
  void setModelImpl(const QVariant &newModel) override {
    if (taken[1]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall1 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall1>(taken[1]);
      call(this, &newModel, &handled);
      if (handled) return;
    }
    QQuickHeaderViewBasePrivate::setModelImpl(newModel);
  }

  //  void QQuickHeaderViewBasePrivate::syncModel()
  void syncModel() override {
    if (taken[2]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall2 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall2>(taken[2]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickHeaderViewBasePrivate::syncModel();
  }

  //  void QQuickHeaderViewBasePrivate::syncSyncView()
  void syncSyncView() override {
    if (taken[3]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall3 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall3>(taken[3]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickHeaderViewBasePrivate::syncSyncView();
  }

  //  QAbstractItemModel
  //      *QQuickHeaderViewBasePrivate::selectionSourceModel()
  QAbstractItemModel *selectionSourceModel() override {
    if (taken[4]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall4 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall4>(taken[4]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QAbstractItemModel *>(given);
    }
    return QQuickHeaderViewBasePrivate::selectionSourceModel();
  }

  //  void QQuickHeaderViewBasePrivate::initItemCallback(int modelIndex,
  //      QObject *item)
  void initItemCallback(int modelIndex, QObject *item) override {
    if (taken[5]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall5 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall5>(taken[5]);
      call(this, modelIndex, item, &handled);
      if (handled) return;
    }
    QQuickHeaderViewBasePrivate::initItemCallback(modelIndex, item);
  }

  //  void QQuickTableViewPrivate::updatePolish()
  void updatePolish() override {
    if (taken[6]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall6 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall6>(taken[6]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::updatePolish();
  }

  //  void QQuickTableViewPrivate::fixup(AxisData &data, qreal minExtent,
  //      qreal maxExtent)
  void fixup(
      QQuickFlickablePrivate::AxisData &data,
      qreal minExtent,
      qreal maxExtent) override {
    if (taken[7]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall7 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall7>(taken[7]);
      call(this, &data, minExtent, maxExtent, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::fixup(data, minExtent, maxExtent);
  }

  //  void QQuickTableViewPrivate::itemCreatedCallback(int modelIndex,
  //      QObject *object)
  void itemCreatedCallback(int modelIndex, QObject *object) override {
    if (taken[8]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall8 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall8>(taken[8]);
      call(this, modelIndex, object, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::itemCreatedCallback(modelIndex, object);
  }

  //  void QQuickTableViewPrivate::itemPooledCallback(int modelIndex,
  //      QObject *object)
  void itemPooledCallback(int modelIndex, QObject *object) override {
    if (taken[9]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall9 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall9>(taken[9]);
      call(this, modelIndex, object, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::itemPooledCallback(modelIndex, object);
  }

  //  void QQuickTableViewPrivate::itemReusedCallback(int modelIndex,
  //      QObject *object)
  void itemReusedCallback(int modelIndex, QObject *object) override {
    if (taken[10]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall10 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall10>(taken[10]);
      call(this, modelIndex, object, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::itemReusedCallback(modelIndex, object);
  }

  //  void QQuickTableViewPrivate::modelUpdated(const QQmlChangeSet
  //      &changeSet, bool reset)
  void modelUpdated(const QQmlChangeSet &changeSet, bool reset) override {
    if (taken[11]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall11 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall11>(taken[11]);
      call(this, &changeSet, reset, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::modelUpdated(changeSet, reset);
  }

  //  void QQuickTableViewPrivate::updateItemProperties(int flatIndex,
  //      QObject *object, bool init)
  void updateItemProperties(
      int flatIndex,
      QObject *object,
      bool init) override {
    if (taken[12]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall12 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall12>(taken[12]);
      call(this, flatIndex, object, init, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::updateItemProperties(flatIndex, object, init);
  }

  //  void QQuickTableViewPrivate::syncWithPendingChanges()
  void syncWithPendingChanges() override {
    if (taken[13]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall13 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall13>(taken[13]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::syncWithPendingChanges();
  }

  //  void QQuickTableViewPrivate::syncDelegate()
  void syncDelegate() override {
    if (taken[14]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall14 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall14>(taken[14]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::syncDelegate();
  }

  //  void QQuickTableViewPrivate::syncDelegateModelAccess()
  void syncDelegateModelAccess() override {
    if (taken[15]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall15 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall15>(taken[15]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::syncDelegateModelAccess();
  }

  //  void QQuickTableViewPrivate::syncPositionView()
  void syncPositionView() override {
    if (taken[16]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall16 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall16>(taken[16]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::syncPositionView();
  }

  //  QQuickItem *QQuickTableViewPrivate::selectionPointerHandlerTarget()
  //      const
  QQuickItem *selectionPointerHandlerTarget() const override {
    if (taken[17]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall17 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall17>(taken[17]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QQuickItem *>(given);
    }
    return QQuickTableViewPrivate::selectionPointerHandlerTarget();
  }

  //  bool QQuickTableViewPrivate::hasSelection() const
  bool hasSelection() const override {
    if (taken[18]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall18 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall18>(taken[18]);
      bool given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickTableViewPrivate::hasSelection();
  }

  //  bool QQuickTableViewPrivate::startSelection(const QPointF &pos,
  //      Qt::KeyboardModifiers modifiers)
  bool startSelection(
      const QPointF &pos,
      Qt::KeyboardModifiers modifiers) override {
    if (taken[19]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall19 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall19>(taken[19]);
      bool given = call(this, &pos, static_cast<int>(modifiers.toInt()), &handled);
      if (handled) return given;
    }
    return QQuickTableViewPrivate::startSelection(pos, modifiers);
  }

  //  void QQuickTableViewPrivate::setSelectionStartPos(const QPointF &pos)
  void setSelectionStartPos(const QPointF &pos) override {
    if (taken[20]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall20 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall20>(taken[20]);
      call(this, &pos, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::setSelectionStartPos(pos);
  }

  //  void QQuickTableViewPrivate::setSelectionEndPos(const QPointF &pos)
  void setSelectionEndPos(const QPointF &pos) override {
    if (taken[21]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall21 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall21>(taken[21]);
      call(this, &pos, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::setSelectionEndPos(pos);
  }

  //  void QQuickTableViewPrivate::clearSelection()
  void clearSelection() override {
    if (taken[22]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall22 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall22>(taken[22]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::clearSelection();
  }

  //  void QQuickTableViewPrivate::normalizeSelection()
  void normalizeSelection() override {
    if (taken[23]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall23 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall23>(taken[23]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::normalizeSelection();
  }

  //  QRectF QQuickTableViewPrivate::selectionRectangle() const
  QRectF selectionRectangle() const override {
    if (taken[24]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall24 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall24>(taken[24]);
      const QRectF * given = call(this, &handled);
      if (handled && given) return *given;
    }
    return QQuickTableViewPrivate::selectionRectangle();
  }

  //  QSizeF QQuickTableViewPrivate::scrollTowardsPoint(const QPointF &pos,
  //      const QSizeF &step)
  QSizeF scrollTowardsPoint(
      const QPointF &pos,
      const QSizeF &step) override {
    if (taken[25]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall25 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall25>(taken[25]);
      const QSizeF * given = call(this, &pos, &step, &handled);
      if (handled && given) return *given;
    }
    return QQuickTableViewPrivate::scrollTowardsPoint(pos, step);
  }

  //  void QQuickTableViewPrivate::updateSelection(const QRect
  //      &oldSelection, const QRect &newSelection)
  void updateSelection(
      const QRect &oldSelection,
      const QRect &newSelection) override {
    if (taken[26]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall26 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall26>(taken[26]);
      call(this, &oldSelection, &newSelection, &handled);
      if (handled) return;
    }
    QQuickTableViewPrivate::updateSelection(oldSelection, newSelection);
  }

  //  void QQuickFlickablePrivate::itemGeometryChanged(QQuickItem *a0,
  //      QQuickGeometryChange a1, const QRectF &a2)
  void itemGeometryChanged(
      QQuickItem *a0,
      QQuickGeometryChange a1,
      const QRectF &a2) override {
    if (taken[27]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall27 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall27>(taken[27]);
      call(this, a0, &a1, &a2, &handled);
      if (handled) return;
    }
    QQuickFlickablePrivate::itemGeometryChanged(a0, a1, a2);
  }

  //  void QQuickFlickablePrivate::addPointerHandler(QQuickPointerHandler
  //      *h)
  void addPointerHandler(QQuickPointerHandler *h) override {
    if (taken[28]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall28 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall28>(taken[28]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickFlickablePrivate::addPointerHandler(h);
  }

  //  bool QQuickFlickablePrivate::wantsPointerEvent(const QPointerEvent
  //      *a0)
  bool wantsPointerEvent(const QPointerEvent *a0) override {
    if (taken[29]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall29 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall29>(taken[29]);
      bool given = call(this, a0, &handled);
      if (handled) return given;
    }
    return QQuickFlickablePrivate::wantsPointerEvent(a0);
  }

  //  void QQuickItemPrivate::removePointerHandler(QQuickPointerHandler *h)
  void removePointerHandler(QQuickPointerHandler *h) override {
    if (taken[30]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall30 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall30>(taken[30]);
      call(this, h, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::removePointerHandler(h);
  }

  //  QtPrivate::QQuickAttachedPropertyPropagator
  //      *QQuickItemPrivate::attachedPropertyPropagator_parent(const
  //      QMetaObject *attachedType)
  QtPrivate::QQuickAttachedPropertyPropagator *attachedPropertyPropagator_parent(
      const QMetaObject *attachedType) override {
    if (taken[31]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall31 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall31>(taken[31]);
      void * given = call(this, attachedType, &handled);
      if (handled) return static_cast<QtPrivate::QQuickAttachedPropertyPropagator *>(given);
    }
    return QQuickItemPrivate::attachedPropertyPropagator_parent(attachedType);
  }

  //  void QQuickItemPrivate::registerAsContainmentMask(QQuickItem *a0,
  //      bool a1)
  void registerAsContainmentMask(QQuickItem *a0, bool a1) override {
    if (taken[32]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall32 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall32>(taken[32]);
      call(this, a0, a1, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::registerAsContainmentMask(a0, a1);
  }

  //  bool QQuickItemPrivate::setLastFocusChangeReason(Qt::FocusReason
  //      reason)
  bool setLastFocusChangeReason(Qt::FocusReason reason) override {
    if (taken[33]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall33 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall33>(taken[33]);
      bool given = call(this, static_cast<int>(reason), &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::setLastFocusChangeReason(reason);
  }

  //  qreal QQuickItemPrivate::getImplicitWidth() const
  qreal getImplicitWidth() const override {
    if (taken[34]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall34 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall34>(taken[34]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitWidth();
  }

  //  qreal QQuickItemPrivate::getImplicitHeight() const
  qreal getImplicitHeight() const override {
    if (taken[35]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall35 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall35>(taken[35]);
      qreal given = call(this, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::getImplicitHeight();
  }

  //  void QQuickItemPrivate::implicitWidthChanged()
  void implicitWidthChanged() override {
    if (taken[36]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall36 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall36>(taken[36]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitWidthChanged();
  }

  //  void QQuickItemPrivate::implicitHeightChanged()
  void implicitHeightChanged() override {
    if (taken[37]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall37 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall37>(taken[37]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::implicitHeightChanged();
  }

#if QT_CONFIG(accessibility)
  //  QAccessible::Role QQuickItemPrivate::accessibleRole() const
  QAccessible::Role accessibleRole() const override {
    if (taken[38]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall38 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall38>(taken[38]);
      int given = call(this, &handled);
      if (handled) return static_cast<QAccessible::Role>(given);
    }
    return QQuickItemPrivate::accessibleRole();
  }
#endif  // QT_CONFIG(accessibility)

  //  bool QQuickItemPrivate::transformChanged(QQuickItem *transformedItem)
  bool transformChanged(QQuickItem *transformedItem) override {
    if (taken[39]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall39 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall39>(taken[39]);
      bool given = call(this, transformedItem, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::transformChanged(transformedItem);
  }

  //  bool QQuickItemPrivate::handlePointerEvent(QPointerEvent *a0, bool
  //      avoidGrabbers)
  bool handlePointerEvent(QPointerEvent *a0, bool avoidGrabbers) override {
    if (taken[40]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall40 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall40>(taken[40]);
      bool given = call(this, a0, avoidGrabbers, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handlePointerEvent(a0, avoidGrabbers);
  }

#if QT_VERSION < QT_VERSION_CHECK(7, 0, 0)
  //  bool QQuickItemPrivate::handleContextMenuEvent(QContextMenuEvent
  //      *event)
  bool handleContextMenuEvent(QContextMenuEvent *event) override {
    if (taken[41]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall41 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall41>(taken[41]);
      bool given = call(this, event, &handled);
      if (handled) return given;
    }
    return QQuickItemPrivate::handleContextMenuEvent(event);
  }
#endif  // QT_VERSION < QT_VERSION_CHECK(7, 0, 0)

  //  void QQuickItemPrivate::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[42]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall42 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall42>(taken[42]);
      call(this, visible, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::setVisible(visible);
  }

  //  QSGTransformNode *QQuickItemPrivate::createTransformNode()
  QSGTransformNode *createTransformNode() override {
    if (taken[43]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall43 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall43>(taken[43]);
      void * given = call(this, &handled);
      if (handled) return static_cast<QSGTransformNode *>(given);
    }
    return QQuickItemPrivate::createTransformNode();
  }

  //  void QQuickItemPrivate::mirrorChange()
  void mirrorChange() override {
    if (taken[44]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall44 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall44>(taken[44]);
      call(this, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::mirrorChange();
  }

  //  void QQuickItemPrivate::dumpItemTree(int indent) const
  void dumpItemTree(int indent) const override {
    if (taken[45]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall45 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall45>(taken[45]);
      call(this, indent, &handled);
      if (handled) return;
    }
    QQuickItemPrivate::dumpItemTree(indent);
  }

#if !defined(QT_NO_DEBUG_STREAM)
  //  void QObjectPrivate::writeToDebugStream(QDebug &a0) const
  void writeToDebugStream(QDebug &a0) const override {
    if (taken[46]) {
      int handled = 0;
      CuteQQuickHorizontalHeaderViewPrivateCall46 call = reinterpret_cast<CuteQQuickHorizontalHeaderViewPrivateCall46>(taken[46]);
      call(this, &a0, &handled);
      if (handled) return;
    }
    QObjectPrivate::writeToDebugStream(a0);
  }
#endif  // !defined(QT_NO_DEBUG_STREAM)
};

//  QQuickHorizontalHeaderView *QQuickHorizontalHeaderViewPrivate::q_func()
extern "C" Q_DECL_EXPORT
QQuickHorizontalHeaderView *ritual_ZN33QQuickHorizontalHeaderViewPrivate6q_funcEv(
    QQuickHorizontalHeaderViewPrivate *self) {
  return self->q_func();
}

//  const QQuickHorizontalHeaderView
//      *QQuickHorizontalHeaderViewPrivate::q_func() const
extern "C" Q_DECL_EXPORT
const QQuickHorizontalHeaderView *ritual_ZNK33QQuickHorizontalHeaderViewPrivate6q_funcEv(
    const QQuickHorizontalHeaderViewPrivate *self) {
  return self->q_func();
}

//  QQuickHorizontalHeaderViewPrivate::QQuickHorizontalHeaderViewPrivate()
extern "C" Q_DECL_EXPORT
QQuickHorizontalHeaderViewPrivate *ritual_ZN33QQuickHorizontalHeaderViewPrivateC1Ev() {
  return new CuteQQuickHorizontalHeaderViewPrivate();
}

//  QQuickHorizontalHeaderViewPrivate::~QQuickHorizontalHeaderViewPrivate()
extern "C" Q_DECL_EXPORT
void ritual_ZN33QQuickHorizontalHeaderViewPrivateD1Ev(
    QQuickHorizontalHeaderViewPrivate *self) {
  delete self;
}

//  a Python function taken by a CuteQQuickHorizontalHeaderViewPrivate, for
//      the function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QQuickHorizontalHeaderViewPrivate(
    QQuickHorizontalHeaderViewPrivate *self,
    const char *key,
    void *call) {
  return static_cast<CuteQQuickHorizontalHeaderViewPrivate *>(self)->take(key, call);
}

#endif  // QT_CONFIG(quick_tableview)

//  Added by dev_tooling.RitualGenerator on 2026-11-29 (phase 2):
//  what the compiler writes itself, data members, lists, and lists
//  in the place of an address and a count.

#if QT_CONFIG(quick_tableview)

//  reads the data member bool
//      QQuickHorizontalHeaderViewPrivate::m_movableColumns
extern "C" Q_DECL_EXPORT
bool ritual_get_33QQuickHorizontalHeaderViewPrivate16m_movableColumns(
    QQuickHorizontalHeaderViewPrivate *self) {
  return self->m_movableColumns;
}

//  writes the data member bool
//      QQuickHorizontalHeaderViewPrivate::m_movableColumns
extern "C" Q_DECL_EXPORT
void ritual_set_33QQuickHorizontalHeaderViewPrivate16m_movableColumns(
    QQuickHorizontalHeaderViewPrivate *self,
    bool value) {
  self->m_movableColumns = value;
}

#endif  // QT_CONFIG(quick_tableview)
