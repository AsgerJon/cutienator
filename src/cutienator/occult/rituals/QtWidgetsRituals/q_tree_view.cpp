//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtreeview.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
#include <QtWidgets/qtreeview.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
#endif
#include <QtGui/qregion.h>
#include <QtWidgets/qstyleoption.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QTreeView may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQTreeView : QTreeView {
  using QTreeView::verticalScrollbarValueChanged;
  using QTreeView::scrollContentsBy;
  using QTreeView::rowsInserted;
  using QTreeView::rowsAboutToBeRemoved;
  using QTreeView::moveCursor;
  using QTreeView::horizontalOffset;
  using QTreeView::verticalOffset;
  using QTreeView::setSelection;
  using QTreeView::visualRegionForSelection;
  using QTreeView::selectedIndexes;
  using QTreeView::changeEvent;
  using QTreeView::timerEvent;
  using QTreeView::paintEvent;
  using QTreeView::drawRow;
  using QTreeView::drawBranches;
  using QTreeView::mousePressEvent;
  using QTreeView::mouseReleaseEvent;
  using QTreeView::mouseDoubleClickEvent;
  using QTreeView::mouseMoveEvent;
  using QTreeView::keyPressEvent;
  using QTreeView::dragMoveEvent;
  using QTreeView::viewportEvent;
  using QTreeView::updateGeometries;
  using QTreeView::viewportSizeHint;
  using QTreeView::sizeHintForColumn;
  using QTreeView::horizontalScrollbarAction;
  using QTreeView::isIndexHidden;
  using QTreeView::selectionChanged;
  using QTreeView::currentChanged;
};

//  A QTreeView that Python can take functions over in. Every QTreeView
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall0)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall2)(const void *, QItemSelectionModel *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall3)(const void *, const QString *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef const QRect * (*CuteQTreeViewCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall5)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef const QModelIndex * (*CuteQTreeViewCall6)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall7)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall8)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall9)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall10)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall11)(const void *, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall12)(const void *, int, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall13)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall14)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef const QModelIndex * (*CuteQTreeViewCall15)(const void *, int, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef int (*CuteQTreeViewCall16)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef int (*CuteQTreeViewCall17)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall18)(const void *, const QRect *, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef const QRegion * (*CuteQTreeViewCall19)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef const QList<QModelIndex> * (*CuteQTreeViewCall20)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall21)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(treeview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall22)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall23)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall24)(const void *, QPainter *, const QStyleOptionViewItem *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall25)(const void *, QPainter *, const QRect *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall26)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall27)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall28)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall29)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall30)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall31)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
typedef bool (*CuteQTreeViewCall32)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall33)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
typedef const QSize * (*CuteQTreeViewCall34)(const void *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef int (*CuteQTreeViewCall35)(const void *, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall36)(const void *, int, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef bool (*CuteQTreeViewCall37)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall38)(const void *, const QItemSelection *, const QItemSelection *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
typedef void (*CuteQTreeViewCall39)(const void *, const QModelIndex *, const QModelIndex *, int *);
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQTreeViewCall40)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void * (*CuteQTreeViewCall41)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef const QVariant * (*CuteQTreeViewCall42)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall43)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall44)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall45)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall46)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall47)(const void *, QWidget *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall48)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall49)(const void *, QObject *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTreeViewCall50)(const void *, const QModelIndex *, int, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQTreeViewCall51)(const void *, const QModelIndex *, const QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQTreeViewCall52)(const void *, int, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall53)(const void *, QStyleOptionViewItem *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTreeViewCall54)(const void *, bool, int *);
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTreeViewCall55)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall56)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall57)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall58)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall59)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall60)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall61)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTreeViewCall62)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTreeViewCall63)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQTreeViewCall64)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQTreeViewCall65)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTreeViewCall66)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTreeViewCall67)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTreeViewCall68)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQTreeViewCall69)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQTreeViewCall70)(const void *, int *);
typedef void (*CuteQTreeViewCall71)(const void *, bool, int *);
typedef int (*CuteQTreeViewCall72)(const void *, int, int *);
typedef bool (*CuteQTreeViewCall73)(const void *, int *);
typedef void * (*CuteQTreeViewCall74)(const void *, int *);
typedef void (*CuteQTreeViewCall75)(const void *, QKeyEvent *, int *);
typedef void (*CuteQTreeViewCall76)(const void *, QEnterEvent *, int *);
typedef void (*CuteQTreeViewCall77)(const void *, QEvent *, int *);
typedef void (*CuteQTreeViewCall78)(const void *, QMoveEvent *, int *);
typedef void (*CuteQTreeViewCall79)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQTreeViewCall80)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQTreeViewCall81)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
typedef void (*CuteQTreeViewCall82)(const void *, QShowEvent *, int *);
typedef void (*CuteQTreeViewCall83)(const void *, QHideEvent *, int *);
typedef bool (*CuteQTreeViewCall84)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQTreeViewCall85)(const void *, int, int *);
typedef void (*CuteQTreeViewCall86)(const void *, QPainter *, int *);
typedef void * (*CuteQTreeViewCall87)(const void *, QPoint *, int *);
typedef void * (*CuteQTreeViewCall88)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeViewCall89)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeViewCall90)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeViewCall91)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTreeViewCall92)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTreeView : public QTreeView {
public:
  using QTreeView::QTreeView;
  void *taken[93] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8setModelEP18QAbstractItemModel")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setRootIndexERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView17setSelectionModelEP19QItemSelectionModel")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14keyboardSearchERK7QString")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView10visualRectERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8scrollToERK11QModelIndexNS_10ScrollHintE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView7indexAtERK6QPoint")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView13doItemsLayoutEv")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView5resetEv")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11dataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9selectAllEv")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView29verticalScrollbarValueChangedEi")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea16scrollContentsByEii")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12rowsInsertedERK11QModelIndexii")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView20rowsAboutToBeRemovedERK11QModelIndexii")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10moveCursorENS_12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16horizontalOffsetEv")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14verticalOffsetEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView24visualRegionForSelectionERK14QItemSelection")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView15selectedIndexesEv")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK9QTreeView7drawRowEP8QPainterRK20QStyleOptionViewItemRK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK9QTreeView12drawBranchesEP8QPainterRK5QRectRK11QModelIndex")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13viewportEventEP6QEvent")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateGeometriesEv")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK19QAbstractScrollArea16viewportSizeHintEv")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView17sizeHintForColumnEi")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView25horizontalScrollbarActionEi")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView13isIndexHiddenERK11QModelIndex")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16selectionChangedERK14QItemSelectionS2_")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14currentChangedERK11QModelIndexS2_")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14sizeHintForRowEi")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView20itemDelegateForIndexERK11QModelIndex")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateEditorDataEv")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView22updateEditorGeometriesEv")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView23verticalScrollbarActionEi")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView31horizontalScrollbarValueChangedEi")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11closeEditorEP7QWidgetN21QAbstractItemDelegate11EndEditHintE")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10commitDataEP7QWidget")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView15editorDestroyedEP7QObject")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView4editERK11QModelIndexNS_11EditTriggerEP6QEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16selectionCommandERK11QModelIndexPK6QEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9startDragE6QFlagsIN2Qt10DropActionEE")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView18initViewItemOptionEP20QStyleOptionViewItem")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[60] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[61] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[62] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[63] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[64] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[65] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13setupViewportEP7QWidget")) {
      taken[66] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[67] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[68] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[69] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[70] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[71] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[72] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[73] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[74] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[75] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[76] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[77] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[78] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[79] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[80] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[81] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[82] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[83] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[84] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[85] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[86] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[87] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[88] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[89] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[90] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[91] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[92] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::setModel(QAbstractItemModel *model)
  void setModel(QAbstractItemModel *model) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTreeViewCall0 cuteCall = reinterpret_cast<CuteQTreeViewCall0>(taken[0]);
      cuteCall(this, model, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::setModel(model);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::setRootIndex(const QModelIndex &index)
  void setRootIndex(const QModelIndex &index) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTreeViewCall1 cuteCall = reinterpret_cast<CuteQTreeViewCall1>(taken[1]);
      cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::setRootIndex(index);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::setSelectionModel(QItemSelectionModel
  //      *selectionModel)
  void setSelectionModel(QItemSelectionModel *selectionModel) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTreeViewCall2 cuteCall = reinterpret_cast<CuteQTreeViewCall2>(taken[2]);
      cuteCall(this, selectionModel, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::setSelectionModel(selectionModel);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::keyboardSearch(const QString &search)
  void keyboardSearch(const QString &search) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTreeViewCall3 cuteCall = reinterpret_cast<CuteQTreeViewCall3>(taken[3]);
      cuteCall(this, &search, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::keyboardSearch(search);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  QRect QTreeView::visualRect(const QModelIndex &index) const
  QRect visualRect(const QModelIndex &index) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTreeViewCall4 cuteCall = reinterpret_cast<CuteQTreeViewCall4>(taken[4]);
      const QRect * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeView::visualRect(index);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::scrollTo(const QModelIndex &index, ScrollHint hint)
  void scrollTo(
      const QModelIndex &index,
      QAbstractItemView::ScrollHint hint) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTreeViewCall5 cuteCall = reinterpret_cast<CuteQTreeViewCall5>(taken[5]);
      cuteCall(this, &index, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::scrollTo(index, hint);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  QModelIndex QTreeView::indexAt(const QPoint &p) const
  QModelIndex indexAt(const QPoint &p) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTreeViewCall6 cuteCall = reinterpret_cast<CuteQTreeViewCall6>(taken[6]);
      const QModelIndex * cuteGiven = cuteCall(this, &p, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeView::indexAt(p);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::doItemsLayout()
  void doItemsLayout() override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTreeViewCall7 cuteCall = reinterpret_cast<CuteQTreeViewCall7>(taken[7]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::doItemsLayout();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::reset()
  void reset() override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTreeViewCall8 cuteCall = reinterpret_cast<CuteQTreeViewCall8>(taken[8]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::reset();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::dataChanged(const QModelIndex &topLeft, const
  //      QModelIndex &bottomRight, const QList<int> &roles)
  void dataChanged(
      const QModelIndex &topLeft,
      const QModelIndex &bottomRight,
      const QList<int> &roles) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTreeViewCall9 cuteCall = reinterpret_cast<CuteQTreeViewCall9>(taken[9]);
      cuteCall(this, &topLeft, &bottomRight, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::dataChanged(topLeft, bottomRight, roles);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::selectAll()
  void selectAll() override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTreeViewCall10 cuteCall = reinterpret_cast<CuteQTreeViewCall10>(taken[10]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::selectAll();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::verticalScrollbarValueChanged(int value)
  void verticalScrollbarValueChanged(int value) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTreeViewCall11 cuteCall = reinterpret_cast<CuteQTreeViewCall11>(taken[11]);
      cuteCall(this, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::verticalScrollbarValueChanged(value);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
  //  void QTreeView::scrollContentsBy(int dx, int dy)
  void scrollContentsBy(int dx, int dy) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTreeViewCall12 cuteCall = reinterpret_cast<CuteQTreeViewCall12>(taken[12]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::scrollContentsBy(dx, dy);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::rowsInserted(const QModelIndex &parent, int start,
  //      int end)
  void rowsInserted(const QModelIndex &parent, int start, int end) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTreeViewCall13 cuteCall = reinterpret_cast<CuteQTreeViewCall13>(taken[13]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::rowsInserted(parent, start, end);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::rowsAboutToBeRemoved(const QModelIndex &parent, int
  //      start, int end)
  void rowsAboutToBeRemoved(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTreeViewCall14 cuteCall = reinterpret_cast<CuteQTreeViewCall14>(taken[14]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::rowsAboutToBeRemoved(parent, start, end);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  QModelIndex QTreeView::moveCursor(CursorAction cursorAction,
  //      Qt::KeyboardModifiers modifiers)
  QModelIndex moveCursor(
      QAbstractItemView::CursorAction cursorAction,
      Qt::KeyboardModifiers modifiers) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTreeViewCall15 cuteCall = reinterpret_cast<CuteQTreeViewCall15>(taken[15]);
      const QModelIndex * cuteGiven = cuteCall(this, static_cast<int>(cursorAction), static_cast<int>(modifiers.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeView::moveCursor(cursorAction, modifiers);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  int QTreeView::horizontalOffset() const
  int horizontalOffset() const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTreeViewCall16 cuteCall = reinterpret_cast<CuteQTreeViewCall16>(taken[16]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeView::horizontalOffset();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  int QTreeView::verticalOffset() const
  int verticalOffset() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTreeViewCall17 cuteCall = reinterpret_cast<CuteQTreeViewCall17>(taken[17]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeView::verticalOffset();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::setSelection(const QRect &rect,
  //      QItemSelectionModel::SelectionFlags command)
  void setSelection(
      const QRect &rect,
      QItemSelectionModel::SelectionFlags command) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTreeViewCall18 cuteCall = reinterpret_cast<CuteQTreeViewCall18>(taken[18]);
      cuteCall(this, &rect, static_cast<int>(command.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::setSelection(rect, command);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  QRegion QTreeView::visualRegionForSelection(const QItemSelection
  //      &selection) const
  QRegion visualRegionForSelection(
      const QItemSelection &selection) const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTreeViewCall19 cuteCall = reinterpret_cast<CuteQTreeViewCall19>(taken[19]);
      const QRegion * cuteGiven = cuteCall(this, &selection, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeView::visualRegionForSelection(selection);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  QModelIndexList QTreeView::selectedIndexes() const
  QModelIndexList selectedIndexes() const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTreeViewCall20 cuteCall = reinterpret_cast<CuteQTreeViewCall20>(taken[20]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeView::selectedIndexes();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(treeview)
  //  void QTreeView::changeEvent(QEvent *event)
  void changeEvent(QEvent *event) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTreeViewCall21 cuteCall = reinterpret_cast<CuteQTreeViewCall21>(taken[21]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::changeEvent(event);
  }
#endif  // QT_CONFIG(treeview)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(treeview)
  //  void QTreeView::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTreeViewCall22 cuteCall = reinterpret_cast<CuteQTreeViewCall22>(taken[22]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::timerEvent(event);
  }
#endif  // QT_CONFIG(treeview)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(treeview)
  //  void QTreeView::paintEvent(QPaintEvent *event)
  void paintEvent(QPaintEvent *event) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTreeViewCall23 cuteCall = reinterpret_cast<CuteQTreeViewCall23>(taken[23]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::paintEvent(event);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(treeview)
  //  void QTreeView::drawRow(QPainter *painter, const QStyleOptionViewItem
  //      &options, const QModelIndex &index) const
  void drawRow(
      QPainter *painter,
      const QStyleOptionViewItem &options,
      const QModelIndex &index) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTreeViewCall24 cuteCall = reinterpret_cast<CuteQTreeViewCall24>(taken[24]);
      cuteCall(this, painter, &options, &index, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::drawRow(painter, options, index);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(treeview)
  //  void QTreeView::drawBranches(QPainter *painter, const QRect &rect,
  //      const QModelIndex &index) const
  void drawBranches(
      QPainter *painter,
      const QRect &rect,
      const QModelIndex &index) const override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTreeViewCall25 cuteCall = reinterpret_cast<CuteQTreeViewCall25>(taken[25]);
      cuteCall(this, painter, &rect, &index, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::drawBranches(painter, rect, index);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(treeview)
  //  void QTreeView::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTreeViewCall26 cuteCall = reinterpret_cast<CuteQTreeViewCall26>(taken[26]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::mousePressEvent(event);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(treeview)
  //  void QTreeView::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTreeViewCall27 cuteCall = reinterpret_cast<CuteQTreeViewCall27>(taken[27]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(treeview)
  //  void QTreeView::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQTreeViewCall28 cuteCall = reinterpret_cast<CuteQTreeViewCall28>(taken[28]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(treeview)
  //  void QTreeView::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQTreeViewCall29 cuteCall = reinterpret_cast<CuteQTreeViewCall29>(taken[29]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(treeview)
  //  void QTreeView::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQTreeViewCall30 cuteCall = reinterpret_cast<CuteQTreeViewCall30>(taken[30]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::keyPressEvent(event);
  }
#endif  // QT_CONFIG(treeview)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(treeview)
  //  void QTreeView::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQTreeViewCall31 cuteCall = reinterpret_cast<CuteQTreeViewCall31>(taken[31]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
  //  bool QTreeView::viewportEvent(QEvent *event)
  bool viewportEvent(QEvent *event) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQTreeViewCall32 cuteCall = reinterpret_cast<CuteQTreeViewCall32>(taken[32]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeView::viewportEvent(event);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::updateGeometries()
  void updateGeometries() override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQTreeViewCall33 cuteCall = reinterpret_cast<CuteQTreeViewCall33>(taken[33]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::updateGeometries();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(treeview)
  //  QSize QTreeView::viewportSizeHint() const
  QSize viewportSizeHint() const override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQTreeViewCall34 cuteCall = reinterpret_cast<CuteQTreeViewCall34>(taken[34]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTreeView::viewportSizeHint();
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  int QTreeView::sizeHintForColumn(int column) const
  int sizeHintForColumn(int column) const override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQTreeViewCall35 cuteCall = reinterpret_cast<CuteQTreeViewCall35>(taken[35]);
      int cuteGiven = cuteCall(this, column, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeView::sizeHintForColumn(column);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::horizontalScrollbarAction(int action)
  void horizontalScrollbarAction(int action) override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQTreeViewCall36 cuteCall = reinterpret_cast<CuteQTreeViewCall36>(taken[36]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::horizontalScrollbarAction(action);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  bool QTreeView::isIndexHidden(const QModelIndex &index) const
  bool isIndexHidden(const QModelIndex &index) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQTreeViewCall37 cuteCall = reinterpret_cast<CuteQTreeViewCall37>(taken[37]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTreeView::isIndexHidden(index);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::selectionChanged(const QItemSelection &selected,
  //      const QItemSelection &deselected)
  void selectionChanged(
      const QItemSelection &selected,
      const QItemSelection &deselected) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQTreeViewCall38 cuteCall = reinterpret_cast<CuteQTreeViewCall38>(taken[38]);
      cuteCall(this, &selected, &deselected, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::selectionChanged(selected, deselected);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(treeview)
  //  void QTreeView::currentChanged(const QModelIndex &current, const
  //      QModelIndex &previous)
  void currentChanged(
      const QModelIndex &current,
      const QModelIndex &previous) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQTreeViewCall39 cuteCall = reinterpret_cast<CuteQTreeViewCall39>(taken[39]);
      cuteCall(this, &current, &previous, &cuteHandled);
      if (cuteHandled) return;
    }
    QTreeView::currentChanged(current, previous);
  }
#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  int QAbstractItemView::sizeHintForRow(int row) const
  int sizeHintForRow(int row) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQTreeViewCall40 cuteCall = reinterpret_cast<CuteQTreeViewCall40>(taken[40]);
      int cuteGiven = cuteCall(this, row, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::sizeHintForRow(row);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  QAbstractItemDelegate *QAbstractItemView::itemDelegateForIndex(const
  //      QModelIndex &index) const
  QAbstractItemDelegate *itemDelegateForIndex(
      const QModelIndex &index) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQTreeViewCall41 cuteCall = reinterpret_cast<CuteQTreeViewCall41>(taken[41]);
      void * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return static_cast<QAbstractItemDelegate *>(cuteGiven);
    }
    return QAbstractItemView::itemDelegateForIndex(index);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  QVariant QAbstractItemView::inputMethodQuery(Qt::InputMethodQuery
  //      query) const
  QVariant inputMethodQuery(Qt::InputMethodQuery query) const override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQTreeViewCall42 cuteCall = reinterpret_cast<CuteQTreeViewCall42>(taken[42]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemView::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorData()
  void updateEditorData() override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQTreeViewCall43 cuteCall = reinterpret_cast<CuteQTreeViewCall43>(taken[43]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorData();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorGeometries()
  void updateEditorGeometries() override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQTreeViewCall44 cuteCall = reinterpret_cast<CuteQTreeViewCall44>(taken[44]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorGeometries();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::verticalScrollbarAction(int action)
  void verticalScrollbarAction(int action) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQTreeViewCall45 cuteCall = reinterpret_cast<CuteQTreeViewCall45>(taken[45]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::verticalScrollbarAction(action);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::horizontalScrollbarValueChanged(int value)
  void horizontalScrollbarValueChanged(int value) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQTreeViewCall46 cuteCall = reinterpret_cast<CuteQTreeViewCall46>(taken[46]);
      cuteCall(this, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::horizontalScrollbarValueChanged(value);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::closeEditor(QWidget *editor,
  //      QAbstractItemDelegate::EndEditHint hint)
  void closeEditor(
      QWidget *editor,
      QAbstractItemDelegate::EndEditHint hint) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQTreeViewCall47 cuteCall = reinterpret_cast<CuteQTreeViewCall47>(taken[47]);
      cuteCall(this, editor, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::closeEditor(editor, hint);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::commitData(QWidget *editor)
  void commitData(QWidget *editor) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQTreeViewCall48 cuteCall = reinterpret_cast<CuteQTreeViewCall48>(taken[48]);
      cuteCall(this, editor, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::commitData(editor);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::editorDestroyed(QObject *editor)
  void editorDestroyed(QObject *editor) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQTreeViewCall49 cuteCall = reinterpret_cast<CuteQTreeViewCall49>(taken[49]);
      cuteCall(this, editor, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::editorDestroyed(editor);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::edit(const QModelIndex &index, EditTrigger
  //      trigger, QEvent *event)
  bool edit(
      const QModelIndex &index,
      QAbstractItemView::EditTrigger trigger,
      QEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQTreeViewCall50 cuteCall = reinterpret_cast<CuteQTreeViewCall50>(taken[50]);
      bool cuteGiven = cuteCall(this, &index, static_cast<int>(trigger), event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::edit(index, trigger, event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  QItemSelectionModel::SelectionFlags
  //      QAbstractItemView::selectionCommand(const QModelIndex &index,
  //      const QEvent *event) const
  QItemSelectionModel::SelectionFlags selectionCommand(
      const QModelIndex &index,
      const QEvent *event) const override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQTreeViewCall51 cuteCall = reinterpret_cast<CuteQTreeViewCall51>(taken[51]);
      int cuteGiven = cuteCall(this, &index, event, &cuteHandled);
      if (cuteHandled) return QFlags<QItemSelectionModel::SelectionFlag>::fromInt(cuteGiven);
    }
    return QAbstractItemView::selectionCommand(index, event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
  //  void QAbstractItemView::startDrag(Qt::DropActions supportedActions)
  void startDrag(Qt::DropActions supportedActions) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQTreeViewCall52 cuteCall = reinterpret_cast<CuteQTreeViewCall52>(taken[52]);
      cuteCall(this, static_cast<int>(supportedActions.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::startDrag(supportedActions);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::initViewItemOption(QStyleOptionViewItem
  //      *option) const
  void initViewItemOption(QStyleOptionViewItem *option) const override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQTreeViewCall53 cuteCall = reinterpret_cast<CuteQTreeViewCall53>(taken[53]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::initViewItemOption(option);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQTreeViewCall54 cuteCall = reinterpret_cast<CuteQTreeViewCall54>(taken[54]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(itemviews)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::event(QEvent *event)
  bool event(QEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQTreeViewCall55 cuteCall = reinterpret_cast<CuteQTreeViewCall55>(taken[55]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::event(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQTreeViewCall56 cuteCall = reinterpret_cast<CuteQTreeViewCall56>(taken[56]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQTreeViewCall57 cuteCall = reinterpret_cast<CuteQTreeViewCall57>(taken[57]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQTreeViewCall58 cuteCall = reinterpret_cast<CuteQTreeViewCall58>(taken[58]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dropEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQTreeViewCall59 cuteCall = reinterpret_cast<CuteQTreeViewCall59>(taken[59]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusInEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQTreeViewCall60 cuteCall = reinterpret_cast<CuteQTreeViewCall60>(taken[60]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusOutEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQTreeViewCall61 cuteCall = reinterpret_cast<CuteQTreeViewCall61>(taken[61]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::resizeEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQTreeViewCall62 cuteCall = reinterpret_cast<CuteQTreeViewCall62>(taken[62]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::inputMethodEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::eventFilter(QObject *object, QEvent *event)
  bool eventFilter(QObject *object, QEvent *event) override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteQTreeViewCall63 cuteCall = reinterpret_cast<CuteQTreeViewCall63>(taken[63]);
      bool cuteGiven = cuteCall(this, object, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::eventFilter(object, event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::minimumSizeHint() const
  QSize minimumSizeHint() const override {
    if (taken[64]) {
      int cuteHandled = 0;
      CuteQTreeViewCall64 cuteCall = reinterpret_cast<CuteQTreeViewCall64>(taken[64]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::minimumSizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::sizeHint() const
  QSize sizeHint() const override {
    if (taken[65]) {
      int cuteHandled = 0;
      CuteQTreeViewCall65 cuteCall = reinterpret_cast<CuteQTreeViewCall65>(taken[65]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::sizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::setupViewport(QWidget *viewport)
  void setupViewport(QWidget *viewport) override {
    if (taken[66]) {
      int cuteHandled = 0;
      CuteQTreeViewCall66 cuteCall = reinterpret_cast<CuteQTreeViewCall66>(taken[66]);
      cuteCall(this, viewport, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::setupViewport(viewport);
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::wheelEvent(QWheelEvent *a0)
  void wheelEvent(QWheelEvent *a0) override {
    if (taken[67]) {
      int cuteHandled = 0;
      CuteQTreeViewCall67 cuteCall = reinterpret_cast<CuteQTreeViewCall67>(taken[67]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::wheelEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(wheelevent)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::contextMenuEvent(QContextMenuEvent *a0)
  void contextMenuEvent(QContextMenuEvent *a0) override {
    if (taken[68]) {
      int cuteHandled = 0;
      CuteQTreeViewCall68 cuteCall = reinterpret_cast<CuteQTreeViewCall68>(taken[68]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::contextMenuEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[69]) {
      int cuteHandled = 0;
      CuteQTreeViewCall69 cuteCall = reinterpret_cast<CuteQTreeViewCall69>(taken[69]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[70]) {
      int cuteHandled = 0;
      CuteQTreeViewCall70 cuteCall = reinterpret_cast<CuteQTreeViewCall70>(taken[70]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[71]) {
      int cuteHandled = 0;
      CuteQTreeViewCall71 cuteCall = reinterpret_cast<CuteQTreeViewCall71>(taken[71]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[72]) {
      int cuteHandled = 0;
      CuteQTreeViewCall72 cuteCall = reinterpret_cast<CuteQTreeViewCall72>(taken[72]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[73]) {
      int cuteHandled = 0;
      CuteQTreeViewCall73 cuteCall = reinterpret_cast<CuteQTreeViewCall73>(taken[73]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[74]) {
      int cuteHandled = 0;
      CuteQTreeViewCall74 cuteCall = reinterpret_cast<CuteQTreeViewCall74>(taken[74]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[75]) {
      int cuteHandled = 0;
      CuteQTreeViewCall75 cuteCall = reinterpret_cast<CuteQTreeViewCall75>(taken[75]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[76]) {
      int cuteHandled = 0;
      CuteQTreeViewCall76 cuteCall = reinterpret_cast<CuteQTreeViewCall76>(taken[76]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[77]) {
      int cuteHandled = 0;
      CuteQTreeViewCall77 cuteCall = reinterpret_cast<CuteQTreeViewCall77>(taken[77]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[78]) {
      int cuteHandled = 0;
      CuteQTreeViewCall78 cuteCall = reinterpret_cast<CuteQTreeViewCall78>(taken[78]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[79]) {
      int cuteHandled = 0;
      CuteQTreeViewCall79 cuteCall = reinterpret_cast<CuteQTreeViewCall79>(taken[79]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[80]) {
      int cuteHandled = 0;
      CuteQTreeViewCall80 cuteCall = reinterpret_cast<CuteQTreeViewCall80>(taken[80]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[81]) {
      int cuteHandled = 0;
      CuteQTreeViewCall81 cuteCall = reinterpret_cast<CuteQTreeViewCall81>(taken[81]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[82]) {
      int cuteHandled = 0;
      CuteQTreeViewCall82 cuteCall = reinterpret_cast<CuteQTreeViewCall82>(taken[82]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[83]) {
      int cuteHandled = 0;
      CuteQTreeViewCall83 cuteCall = reinterpret_cast<CuteQTreeViewCall83>(taken[83]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::hideEvent(event);
  }

  //  bool QWidget::nativeEvent(const QByteArray &eventType, void *message,
  //      qintptr *result)
  bool nativeEvent(
      const QByteArray &eventType,
      void *message,
      qintptr *result) override {
    if (taken[84]) {
      int cuteHandled = 0;
      CuteQTreeViewCall84 cuteCall = reinterpret_cast<CuteQTreeViewCall84>(taken[84]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[85]) {
      int cuteHandled = 0;
      CuteQTreeViewCall85 cuteCall = reinterpret_cast<CuteQTreeViewCall85>(taken[85]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[86]) {
      int cuteHandled = 0;
      CuteQTreeViewCall86 cuteCall = reinterpret_cast<CuteQTreeViewCall86>(taken[86]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[87]) {
      int cuteHandled = 0;
      CuteQTreeViewCall87 cuteCall = reinterpret_cast<CuteQTreeViewCall87>(taken[87]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[88]) {
      int cuteHandled = 0;
      CuteQTreeViewCall88 cuteCall = reinterpret_cast<CuteQTreeViewCall88>(taken[88]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[89]) {
      int cuteHandled = 0;
      CuteQTreeViewCall89 cuteCall = reinterpret_cast<CuteQTreeViewCall89>(taken[89]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[90]) {
      int cuteHandled = 0;
      CuteQTreeViewCall90 cuteCall = reinterpret_cast<CuteQTreeViewCall90>(taken[90]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[91]) {
      int cuteHandled = 0;
      CuteQTreeViewCall91 cuteCall = reinterpret_cast<CuteQTreeViewCall91>(taken[91]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[92]) {
      int cuteHandled = 0;
      CuteQTreeViewCall92 cuteCall = reinterpret_cast<CuteQTreeViewCall92>(taken[92]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::disconnectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

  //  The extra method list of the class of Python this object is
  //  of: one for each class, made by ritual_cute_class_meta and
  //  handed over by ritual_cute_set_class_meta, with the function
  //  running its methods (cuteMetaInvoke of cute_slot_object). Qt
  //  asks 'metaObject()' for the list, as of every class moc
  //  wrote.
  const QMetaObject *cuteClassMeta = nullptr;
  int (*cuteMetaInvoke)(QObject *, const QMetaObject *, int,
                        void **) = nullptr;

  const QMetaObject *metaObject() const override {
    return cuteClassMeta ? cuteClassMeta : QTreeView::metaObject();
  }

  //  Takes the extra method list (the index -0x43757465 is 'Cute'
  //  in ASCII) and its function, and hands that function each
  //  call of a method of the list by its number, with the list
  //  the method is in and its place there; every other call goes
  //  to Qt. The lists of the classes of Python a class is built
  //  on come before its own, as moc chains them. A list Python
  //  made has no 'static_metacall', where every one moc wrote has
  //  one: so no 'staticMetaObject' is named, which Qt does not
  //  offer for every class.
  int qt_metacall(QMetaObject::Call cuteKind, int cuteIndex,
                  void **cuteArguments) override {
    if (cuteKind == QMetaObject::CustomCall
        && cuteIndex == -0x43757465) {
      cuteClassMeta =
          static_cast<const QMetaObject *>(cuteArguments[0]);
      cuteMetaInvoke = reinterpret_cast<int (*)(
          QObject *, const QMetaObject *, int, void **)>(
          cuteArguments[1]);
      return 1;
    }
    if (cuteKind == QMetaObject::InvokeMetaMethod
        && cuteClassMeta && cuteMetaInvoke) {
      const QMetaObject *cuteOwner = cuteClassMeta;
      while (cuteOwner && cuteIndex < cuteOwner->methodOffset())
        cuteOwner = cuteOwner->superClass();
      if (cuteOwner && !cuteOwner->d.static_metacall)
        return cuteMetaInvoke(this, cuteOwner,
                              cuteIndex
                              - cuteOwner->methodOffset(),
                              cuteArguments);
    }
    return QTreeView::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTreeView::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QTreeView10metaObjectEv(
    const QTreeView *self) {
  return self->metaObject();
}

//  void *QTreeView::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QTreeView11qt_metacastEPKc(QTreeView *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTreeView::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QTreeView11qt_metacallEN11QMetaObject4CallEiPPv(
    QTreeView *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTreeView::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QTreeView2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTreeView::tr(s, c, n));
}

//  QTreeView::QTreeView(QWidget *parent)
extern "C" Q_DECL_EXPORT
QTreeView *ritual_ZN9QTreeViewC1EP7QWidget(QWidget *parent) {
  return new CuteQTreeView(parent);
}

//  QTreeView::~QTreeView()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeViewD1Ev(QTreeView *self) {
  delete self;
}

//  void QTreeView::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView8setModelEP18QAbstractItemModel(
    QTreeView *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  void QTreeView::setRootIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView12setRootIndexERK11QModelIndex(
    QTreeView *self,
    const QModelIndex *index) {
  self->setRootIndex(*index);
}

//  void QTreeView::setSelectionModel(QItemSelectionModel *selectionModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView17setSelectionModelEP19QItemSelectionModel(
    QTreeView *self,
    QItemSelectionModel *selectionModel) {
  self->setSelectionModel(selectionModel);
}

//  QHeaderView *QTreeView::header() const
extern "C" Q_DECL_EXPORT
QHeaderView *ritual_ZNK9QTreeView6headerEv(const QTreeView *self) {
  return self->header();
}

//  void QTreeView::setHeader(QHeaderView *header)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView9setHeaderEP11QHeaderView(
    QTreeView *self,
    QHeaderView *header) {
  self->setHeader(header);
}

//  int QTreeView::autoExpandDelay() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView15autoExpandDelayEv(const QTreeView *self) {
  return self->autoExpandDelay();
}

//  void QTreeView::setAutoExpandDelay(int delay)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView18setAutoExpandDelayEi(QTreeView *self, int delay) {
  self->setAutoExpandDelay(delay);
}

//  int QTreeView::indentation() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView11indentationEv(const QTreeView *self) {
  return self->indentation();
}

//  void QTreeView::setIndentation(int i)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView14setIndentationEi(QTreeView *self, int i) {
  self->setIndentation(i);
}

//  void QTreeView::resetIndentation()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView16resetIndentationEv(QTreeView *self) {
  self->resetIndentation();
}

//  bool QTreeView::rootIsDecorated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView15rootIsDecoratedEv(const QTreeView *self) {
  return self->rootIsDecorated();
}

//  void QTreeView::setRootIsDecorated(bool show)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView18setRootIsDecoratedEb(QTreeView *self, bool show) {
  self->setRootIsDecorated(show);
}

//  bool QTreeView::uniformRowHeights() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView17uniformRowHeightsEv(const QTreeView *self) {
  return self->uniformRowHeights();
}

//  void QTreeView::setUniformRowHeights(bool uniform)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView20setUniformRowHeightsEb(
    QTreeView *self,
    bool uniform) {
  self->setUniformRowHeights(uniform);
}

//  bool QTreeView::itemsExpandable() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView15itemsExpandableEv(const QTreeView *self) {
  return self->itemsExpandable();
}

//  void QTreeView::setItemsExpandable(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView18setItemsExpandableEb(
    QTreeView *self,
    bool enable) {
  self->setItemsExpandable(enable);
}

//  bool QTreeView::expandsOnDoubleClick() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView20expandsOnDoubleClickEv(const QTreeView *self) {
  return self->expandsOnDoubleClick();
}

//  void QTreeView::setExpandsOnDoubleClick(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView23setExpandsOnDoubleClickEb(
    QTreeView *self,
    bool enable) {
  self->setExpandsOnDoubleClick(enable);
}

//  int QTreeView::columnViewportPosition(int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView22columnViewportPositionEi(
    const QTreeView *self,
    int column) {
  return self->columnViewportPosition(column);
}

//  int QTreeView::columnWidth(int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView11columnWidthEi(const QTreeView *self, int column) {
  return self->columnWidth(column);
}

//  void QTreeView::setColumnWidth(int column, int width)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView14setColumnWidthEii(
    QTreeView *self,
    int column,
    int width) {
  self->setColumnWidth(column, width);
}

//  int QTreeView::columnAt(int x) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView8columnAtEi(const QTreeView *self, int x) {
  return self->columnAt(x);
}

//  bool QTreeView::isColumnHidden(int column) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView14isColumnHiddenEi(
    const QTreeView *self,
    int column) {
  return self->isColumnHidden(column);
}

//  void QTreeView::setColumnHidden(int column, bool hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView15setColumnHiddenEib(
    QTreeView *self,
    int column,
    bool hide) {
  self->setColumnHidden(column, hide);
}

//  bool QTreeView::isHeaderHidden() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView14isHeaderHiddenEv(const QTreeView *self) {
  return self->isHeaderHidden();
}

//  void QTreeView::setHeaderHidden(bool hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView15setHeaderHiddenEb(QTreeView *self, bool hide) {
  self->setHeaderHidden(hide);
}

//  bool QTreeView::isRowHidden(int row, const QModelIndex &parent) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView11isRowHiddenEiRK11QModelIndex(
    const QTreeView *self,
    int row,
    const QModelIndex *parent) {
  return self->isRowHidden(row, *parent);
}

//  void QTreeView::setRowHidden(int row, const QModelIndex &parent, bool
//      hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView12setRowHiddenEiRK11QModelIndexb(
    QTreeView *self,
    int row,
    const QModelIndex *parent,
    bool hide) {
  self->setRowHidden(row, *parent, hide);
}

//  bool QTreeView::isFirstColumnSpanned(int row, const QModelIndex &parent)
//      const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView20isFirstColumnSpannedEiRK11QModelIndex(
    const QTreeView *self,
    int row,
    const QModelIndex *parent) {
  return self->isFirstColumnSpanned(row, *parent);
}

//  void QTreeView::setFirstColumnSpanned(int row, const QModelIndex &parent,
//      bool span)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView21setFirstColumnSpannedEiRK11QModelIndexb(
    QTreeView *self,
    int row,
    const QModelIndex *parent,
    bool span) {
  self->setFirstColumnSpanned(row, *parent, span);
}

//  bool QTreeView::isExpanded(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView10isExpandedERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return self->isExpanded(*index);
}

//  void QTreeView::setExpanded(const QModelIndex &index, bool expand)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11setExpandedERK11QModelIndexb(
    QTreeView *self,
    const QModelIndex *index,
    bool expand) {
  self->setExpanded(*index, expand);
}

//  void QTreeView::setSortingEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView17setSortingEnabledEb(QTreeView *self, bool enable) {
  self->setSortingEnabled(enable);
}

//  bool QTreeView::isSortingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView16isSortingEnabledEv(const QTreeView *self) {
  return self->isSortingEnabled();
}

//  void QTreeView::setAnimated(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11setAnimatedEb(QTreeView *self, bool enable) {
  self->setAnimated(enable);
}

//  bool QTreeView::isAnimated() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView10isAnimatedEv(const QTreeView *self) {
  return self->isAnimated();
}

//  void QTreeView::setAllColumnsShowFocus(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView22setAllColumnsShowFocusEb(
    QTreeView *self,
    bool enable) {
  self->setAllColumnsShowFocus(enable);
}

//  bool QTreeView::allColumnsShowFocus() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView19allColumnsShowFocusEv(const QTreeView *self) {
  return self->allColumnsShowFocus();
}

//  void QTreeView::setWordWrap(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11setWordWrapEb(QTreeView *self, bool on) {
  self->setWordWrap(on);
}

//  bool QTreeView::wordWrap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView8wordWrapEv(const QTreeView *self) {
  return self->wordWrap();
}

//  void QTreeView::setTreePosition(int logicalIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView15setTreePositionEi(
    QTreeView *self,
    int logicalIndex) {
  self->setTreePosition(logicalIndex);
}

//  int QTreeView::treePosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView12treePositionEv(const QTreeView *self) {
  return self->treePosition();
}

//  void QTreeView::keyboardSearch(const QString &search)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView14keyboardSearchERK7QString(
    QTreeView *self,
    const QString *search) {
  self->keyboardSearch(*search);
}

//  QRect QTreeView::visualRect(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK9QTreeView10visualRectERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return new QRect(self->visualRect(*index));
}

//  QRect QTreeView::itemDecorationRect(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK9QTreeView18itemDecorationRectERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return new QRect(self->itemDecorationRect(*index));
}

//  void QTreeView::scrollTo(const QModelIndex &index, ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView8scrollToERK11QModelIndexN17QAbstractItemView10ScrollHintE(
    QTreeView *self,
    const QModelIndex *index,
    QAbstractItemView::ScrollHint hint) {
  self->scrollTo(*index, hint);
}

//  QModelIndex QTreeView::indexAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK9QTreeView7indexAtERK6QPoint(
    const QTreeView *self,
    const QPoint *p) {
  return new QModelIndex(self->indexAt(*p));
}

//  QModelIndex QTreeView::indexAbove(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK9QTreeView10indexAboveERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return new QModelIndex(self->indexAbove(*index));
}

//  QModelIndex QTreeView::indexBelow(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK9QTreeView10indexBelowERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return new QModelIndex(self->indexBelow(*index));
}

//  void QTreeView::doItemsLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView13doItemsLayoutEv(QTreeView *self) {
  self->doItemsLayout();
}

//  void QTreeView::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView5resetEv(QTreeView *self) {
  self->reset();
}

//  void QTreeView::dataChanged(const QModelIndex &topLeft, const QModelIndex
//      &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11dataChangedERK11QModelIndexS2_RK5QListIiE(
    QTreeView *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->dataChanged(*topLeft, *bottomRight, *roles);
}

//  void QTreeView::selectAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView9selectAllEv(QTreeView *self) {
  self->selectAll();
}

//  void QTreeView::expanded(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView8expandedERK11QModelIndex(
    QTreeView *self,
    const QModelIndex *index) {
  self->expanded(*index);
}

//  void QTreeView::collapsed(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView9collapsedERK11QModelIndex(
    QTreeView *self,
    const QModelIndex *index) {
  self->collapsed(*index);
}

//  void QTreeView::hideColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView10hideColumnEi(QTreeView *self, int column) {
  self->hideColumn(column);
}

//  void QTreeView::showColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView10showColumnEi(QTreeView *self, int column) {
  self->showColumn(column);
}

//  void QTreeView::expand(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView6expandERK11QModelIndex(
    QTreeView *self,
    const QModelIndex *index) {
  self->expand(*index);
}

//  void QTreeView::collapse(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView8collapseERK11QModelIndex(
    QTreeView *self,
    const QModelIndex *index) {
  self->collapse(*index);
}

//  void QTreeView::resizeColumnToContents(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView22resizeColumnToContentsEi(
    QTreeView *self,
    int column) {
  self->resizeColumnToContents(column);
}

//  void QTreeView::sortByColumn(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView12sortByColumnEiN2Qt9SortOrderE(
    QTreeView *self,
    int column,
    Qt::SortOrder order) {
  self->sortByColumn(column, order);
}

//  void QTreeView::expandAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView9expandAllEv(QTreeView *self) {
  self->expandAll();
}

//  void QTreeView::expandRecursively(const QModelIndex &index, int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView17expandRecursivelyERK11QModelIndexi(
    QTreeView *self,
    const QModelIndex *index,
    int depth) {
  self->expandRecursively(*index, depth);
}

//  void QTreeView::collapseAll()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11collapseAllEv(QTreeView *self) {
  self->collapseAll();
}

//  void QTreeView::expandToDepth(int depth)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView13expandToDepthEi(QTreeView *self, int depth) {
  self->expandToDepth(depth);
}

//  void QTreeView::columnResized(int column, int oldSize, int newSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView13columnResizedEiii(
    QTreeView *self,
    int column,
    int oldSize,
    int newSize) {
  self->columnResized(column, oldSize, newSize);
}

//  void QTreeView::columnCountChanged(int oldCount, int newCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView18columnCountChangedEii(
    QTreeView *self,
    int oldCount,
    int newCount) {
  self->columnCountChanged(oldCount, newCount);
}

//  void QTreeView::columnMoved()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11columnMovedEv(QTreeView *self) {
  self->columnMoved();
}

//  void QTreeView::reexpand()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView8reexpandEv(QTreeView *self) {
  self->reexpand();
}

//  void QTreeView::rowsRemoved(const QModelIndex &parent, int first, int
//      last)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11rowsRemovedERK11QModelIndexii(
    QTreeView *self,
    const QModelIndex *parent,
    int first,
    int last) {
  self->rowsRemoved(*parent, first, last);
}

//  void QTreeView::verticalScrollbarValueChanged(int value)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView29verticalScrollbarValueChangedEi(
    QTreeView *self,
    int value) {
  self->verticalScrollbarValueChanged(value);
}

//  QTreeView::QTreeView(QTreeViewPrivate &dd, QWidget *parent)
extern "C" Q_DECL_EXPORT
QTreeView *ritual_ZN9QTreeViewC1ER16QTreeViewPrivateP7QWidget(
    QTreeViewPrivate *dd,
    QWidget *parent) {
  return new CuteQTreeView(*dd, parent);
}

//  void QTreeView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView16scrollContentsByEii(
    QTreeView *self,
    int dx,
    int dy) {
  self->scrollContentsBy(dx, dy);
}

//  void QTreeView::rowsInserted(const QModelIndex &parent, int start, int
//      end)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView12rowsInsertedERK11QModelIndexii(
    QTreeView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->rowsInserted(*parent, start, end);
}

//  void QTreeView::rowsAboutToBeRemoved(const QModelIndex &parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView20rowsAboutToBeRemovedERK11QModelIndexii(
    QTreeView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->rowsAboutToBeRemoved(*parent, start, end);
}

//  QModelIndex QTreeView::moveCursor(CursorAction cursorAction,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN9QTreeView10moveCursorEN17QAbstractItemView12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE(
    QTreeView *self,
    QAbstractItemView::CursorAction cursorAction,
    int modifiers) {
  return new QModelIndex(
      self->moveCursor(
          cursorAction,
          QFlags<Qt::KeyboardModifier>::fromInt(modifiers)));
}

//  int QTreeView::horizontalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView16horizontalOffsetEv(const QTreeView *self) {
  return self->horizontalOffset();
}

//  int QTreeView::verticalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView14verticalOffsetEv(const QTreeView *self) {
  return self->verticalOffset();
}

//  void QTreeView::setSelection(const QRect &rect,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QTreeView *self,
    const QRect *rect,
    int command) {
  self->setSelection(
      *rect,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  QRegion QTreeView::visualRegionForSelection(const QItemSelection
//      &selection) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK9QTreeView24visualRegionForSelectionERK14QItemSelection(
    const QTreeView *self,
    const QItemSelection *selection) {
  return new QRegion(self->visualRegionForSelection(*selection));
}

//  QModelIndexList QTreeView::selectedIndexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK9QTreeView15selectedIndexesEv(
    const QTreeView *self) {
  return new QList<QModelIndex>(self->selectedIndexes());
}

//  void QTreeView::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView11changeEventEP6QEvent(
    QTreeView *self,
    QEvent *event) {
  self->changeEvent(event);
}

//  void QTreeView::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView10timerEventEP11QTimerEvent(
    QTreeView *self,
    QTimerEvent *event) {
  self->timerEvent(event);
}

//  void QTreeView::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView10paintEventEP11QPaintEvent(
    QTreeView *self,
    QPaintEvent *event) {
  self->paintEvent(event);
}

//  void QTreeView::drawTree(QPainter *painter, const QRegion &region) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9QTreeView8drawTreeEP8QPainterRK7QRegion(
    const QTreeView *self,
    QPainter *painter,
    const QRegion *region) {
  self->drawTree(painter, *region);
}

//  void QTreeView::drawRow(QPainter *painter, const QStyleOptionViewItem
//      &options, const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9QTreeView7drawRowEP8QPainterRK20QStyleOptionViewItemRK11QModelIndex(
    const QTreeView *self,
    QPainter *painter,
    const QStyleOptionViewItem *options,
    const QModelIndex *index) {
  self->drawRow(painter, *options, *index);
}

//  void QTreeView::drawBranches(QPainter *painter, const QRect &rect, const
//      QModelIndex &index) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9QTreeView12drawBranchesEP8QPainterRK5QRectRK11QModelIndex(
    const QTreeView *self,
    QPainter *painter,
    const QRect *rect,
    const QModelIndex *index) {
  self->drawBranches(painter, *rect, *index);
}

//  void QTreeView::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView15mousePressEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  self->mousePressEvent(event);
}

//  void QTreeView::mouseReleaseEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView17mouseReleaseEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  self->mouseReleaseEvent(event);
}

//  void QTreeView::mouseDoubleClickEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView21mouseDoubleClickEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  self->mouseDoubleClickEvent(event);
}

//  void QTreeView::mouseMoveEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView14mouseMoveEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  self->mouseMoveEvent(event);
}

//  void QTreeView::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView13keyPressEventEP9QKeyEvent(
    QTreeView *self,
    QKeyEvent *event) {
  self->keyPressEvent(event);
}

#if QT_CONFIG(draganddrop)
//  void QTreeView::dragMoveEvent(QDragMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView13dragMoveEventEP14QDragMoveEvent(
    QTreeView *self,
    QDragMoveEvent *event) {
  self->dragMoveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  bool QTreeView::viewportEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QTreeView13viewportEventEP6QEvent(
    QTreeView *self,
    QEvent *event) {
  return self->viewportEvent(event);
}

//  void QTreeView::updateGeometries()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView16updateGeometriesEv(QTreeView *self) {
  self->updateGeometries();
}

//  QSize QTreeView::viewportSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9QTreeView16viewportSizeHintEv(const QTreeView *self) {
  return new QSize(self->viewportSizeHint());
}

//  int QTreeView::sizeHintForColumn(int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView17sizeHintForColumnEi(
    const QTreeView *self,
    int column) {
  return self->sizeHintForColumn(column);
}

//  int QTreeView::indexRowSizeHint(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView16indexRowSizeHintERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return self->indexRowSizeHint(*index);
}

//  int QTreeView::rowHeight(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView9rowHeightERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return self->rowHeight(*index);
}

//  void QTreeView::horizontalScrollbarAction(int action)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView25horizontalScrollbarActionEi(
    QTreeView *self,
    int action) {
  self->horizontalScrollbarAction(action);
}

//  bool QTreeView::isIndexHidden(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QTreeView13isIndexHiddenERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return self->isIndexHidden(*index);
}

//  void QTreeView::selectionChanged(const QItemSelection &selected, const
//      QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView16selectionChangedERK14QItemSelectionS2_(
    QTreeView *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  self->selectionChanged(*selected, *deselected);
}

//  void QTreeView::currentChanged(const QModelIndex &current, const
//      QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QTreeView14currentChangedERK11QModelIndexS2_(
    QTreeView *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  self->currentChanged(*current, *previous);
}

//  int QTreeView::visualIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QTreeView11visualIndexERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return self->visualIndex(*index);
}

//  QTreeViewPrivate *QTreeView::d_func()
extern "C" Q_DECL_EXPORT
QTreeViewPrivate *ritual_ZN9QTreeView6d_funcEv(QTreeView *self) {
  return self->d_func();
}

//  const QTreeViewPrivate *QTreeView::d_func() const
extern "C" Q_DECL_EXPORT
const QTreeViewPrivate *ritual_ZNK9QTreeView6d_funcEv(
    const QTreeView *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQTreeView, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTreeView(QTreeView *self, const char *key, void *call) {
  return static_cast<CuteQTreeView *>(self)->take(key, call);
}

//  the method list moc wrote for QTreeView, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTreeView() {
  return &QTreeView::staticMetaObject;
}

//  void QTreeView::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView8setModelEP18QAbstractItemModel(
    QTreeView *self,
    QAbstractItemModel *model) {
  self->QTreeView::setModel(model);
}

//  void QTreeView::setRootIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView12setRootIndexERK11QModelIndex(
    QTreeView *self,
    const QModelIndex *index) {
  self->QTreeView::setRootIndex(*index);
}

//  void QTreeView::setSelectionModel(QItemSelectionModel *selectionModel)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView17setSelectionModelEP19QItemSelectionModel(
    QTreeView *self,
    QItemSelectionModel *selectionModel) {
  self->QTreeView::setSelectionModel(selectionModel);
}

//  void QTreeView::keyboardSearch(const QString &search)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView14keyboardSearchERK7QString(
    QTreeView *self,
    const QString *search) {
  self->QTreeView::keyboardSearch(*search);
}

//  QRect QTreeView::visualRect(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK9QTreeView10visualRectERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return new QRect(self->QTreeView::visualRect(*index));
}

//  void QTreeView::scrollTo(const QModelIndex &index, ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView8scrollToERK11QModelIndexN17QAbstractItemView10ScrollHintE(
    QTreeView *self,
    const QModelIndex *index,
    QAbstractItemView::ScrollHint hint) {
  self->QTreeView::scrollTo(*index, hint);
}

//  QModelIndex QTreeView::indexAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK9QTreeView7indexAtERK6QPoint(
    const QTreeView *self,
    const QPoint *p) {
  return new QModelIndex(self->QTreeView::indexAt(*p));
}

//  void QTreeView::doItemsLayout()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView13doItemsLayoutEv(QTreeView *self) {
  self->QTreeView::doItemsLayout();
}

//  void QTreeView::reset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView5resetEv(QTreeView *self) {
  self->QTreeView::reset();
}

//  void QTreeView::selectAll()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView9selectAllEv(QTreeView *self) {
  self->QTreeView::selectAll();
}

//  void QTreeView::verticalScrollbarValueChanged(int value)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView29verticalScrollbarValueChangedEi(
    QTreeView *self,
    int value) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::verticalScrollbarValueChanged(
      value);
}

//  void QTreeView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView16scrollContentsByEii(
    QTreeView *self,
    int dx,
    int dy) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::scrollContentsBy(dx, dy);
}

//  void QTreeView::rowsInserted(const QModelIndex &parent, int start, int
//      end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView12rowsInsertedERK11QModelIndexii(
    QTreeView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::rowsInserted(
      *parent,
      start,
      end);
}

//  void QTreeView::rowsAboutToBeRemoved(const QModelIndex &parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView20rowsAboutToBeRemovedERK11QModelIndexii(
    QTreeView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::rowsAboutToBeRemoved(
      *parent,
      start,
      end);
}

//  int QTreeView::horizontalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK9QTreeView16horizontalOffsetEv(const QTreeView *self) {
  return static_cast<const OwnQTreeView *>(self)->OwnQTreeView::horizontalOffset();
}

//  int QTreeView::verticalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK9QTreeView14verticalOffsetEv(const QTreeView *self) {
  return static_cast<const OwnQTreeView *>(self)->OwnQTreeView::verticalOffset();
}

//  void QTreeView::setSelection(const QRect &rect,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QTreeView *self,
    const QRect *rect,
    int command) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::setSelection(
      *rect,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  QRegion QTreeView::visualRegionForSelection(const QItemSelection
//      &selection) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_own_ZNK9QTreeView24visualRegionForSelectionERK14QItemSelection(
    const QTreeView *self,
    const QItemSelection *selection) {
  return new QRegion(
      static_cast<const OwnQTreeView *>(self)->OwnQTreeView::visualRegionForSelection(
          *selection));
}

//  void QTreeView::changeEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView11changeEventEP6QEvent(
    QTreeView *self,
    QEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::changeEvent(event);
}

//  void QTreeView::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView10timerEventEP11QTimerEvent(
    QTreeView *self,
    QTimerEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::timerEvent(event);
}

//  void QTreeView::paintEvent(QPaintEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView10paintEventEP11QPaintEvent(
    QTreeView *self,
    QPaintEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::paintEvent(event);
}

//  void QTreeView::drawRow(QPainter *painter, const QStyleOptionViewItem
//      &options, const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK9QTreeView7drawRowEP8QPainterRK20QStyleOptionViewItemRK11QModelIndex(
    const QTreeView *self,
    QPainter *painter,
    const QStyleOptionViewItem *options,
    const QModelIndex *index) {
  static_cast<const OwnQTreeView *>(self)->OwnQTreeView::drawRow(
      painter,
      *options,
      *index);
}

//  void QTreeView::drawBranches(QPainter *painter, const QRect &rect, const
//      QModelIndex &index) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK9QTreeView12drawBranchesEP8QPainterRK5QRectRK11QModelIndex(
    const QTreeView *self,
    QPainter *painter,
    const QRect *rect,
    const QModelIndex *index) {
  static_cast<const OwnQTreeView *>(self)->OwnQTreeView::drawBranches(
      painter,
      *rect,
      *index);
}

//  void QTreeView::mousePressEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView15mousePressEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::mousePressEvent(event);
}

//  void QTreeView::mouseReleaseEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView17mouseReleaseEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::mouseReleaseEvent(event);
}

//  void QTreeView::mouseDoubleClickEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView21mouseDoubleClickEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::mouseDoubleClickEvent(
      event);
}

//  void QTreeView::mouseMoveEvent(QMouseEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView14mouseMoveEventEP11QMouseEvent(
    QTreeView *self,
    QMouseEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::mouseMoveEvent(event);
}

//  void QTreeView::keyPressEvent(QKeyEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView13keyPressEventEP9QKeyEvent(
    QTreeView *self,
    QKeyEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::keyPressEvent(event);
}

#if QT_CONFIG(draganddrop)
//  void QTreeView::dragMoveEvent(QDragMoveEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView13dragMoveEventEP14QDragMoveEvent(
    QTreeView *self,
    QDragMoveEvent *event) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::dragMoveEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  bool QTreeView::viewportEvent(QEvent *event)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QTreeView13viewportEventEP6QEvent(
    QTreeView *self,
    QEvent *event) {
  return static_cast<OwnQTreeView *>(self)->OwnQTreeView::viewportEvent(
      event);
}

//  void QTreeView::updateGeometries()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView16updateGeometriesEv(QTreeView *self) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::updateGeometries();
}

//  QSize QTreeView::viewportSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK9QTreeView16viewportSizeHintEv(const QTreeView *self) {
  return new QSize(
      static_cast<const OwnQTreeView *>(self)->OwnQTreeView::viewportSizeHint());
}

//  int QTreeView::sizeHintForColumn(int column) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK9QTreeView17sizeHintForColumnEi(
    const QTreeView *self,
    int column) {
  return static_cast<const OwnQTreeView *>(self)->OwnQTreeView::sizeHintForColumn(
      column);
}

//  void QTreeView::horizontalScrollbarAction(int action)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView25horizontalScrollbarActionEi(
    QTreeView *self,
    int action) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::horizontalScrollbarAction(
      action);
}

//  bool QTreeView::isIndexHidden(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QTreeView13isIndexHiddenERK11QModelIndex(
    const QTreeView *self,
    const QModelIndex *index) {
  return static_cast<const OwnQTreeView *>(self)->OwnQTreeView::isIndexHidden(
      *index);
}

//  void QTreeView::selectionChanged(const QItemSelection &selected, const
//      QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView16selectionChangedERK14QItemSelectionS2_(
    QTreeView *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::selectionChanged(
      *selected,
      *deselected);
}

//  void QTreeView::currentChanged(const QModelIndex &current, const
//      QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView14currentChangedERK11QModelIndexS2_(
    QTreeView *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  static_cast<OwnQTreeView *>(self)->OwnQTreeView::currentChanged(
      *current,
      *previous);
}

#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(treeview)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(treeview)
#if QT_CONFIG(treeview)

//  QModelIndex QTreeView::moveCursor(CursorAction cursorAction,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZN9QTreeView10moveCursorEN17QAbstractItemView12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE(
    QTreeView *self,
    QAbstractItemView::CursorAction cursorAction,
    int modifiers) {
  return new QModelIndex(
      static_cast<OwnQTreeView *>(self)->OwnQTreeView::moveCursor(
          cursorAction,
          QFlags<Qt::KeyboardModifier>::fromInt(modifiers)));
}

#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(treeview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(treeview)
#if QT_CONFIG(treeview)

//  void QTreeView::dataChanged(const QModelIndex &topLeft, const QModelIndex
//      &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QTreeView11dataChangedERK11QModelIndexS2_RK5QListIiE(
    QTreeView *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->QTreeView::dataChanged(*topLeft, *bottomRight, *roles);
}

//  QModelIndexList QTreeView::selectedIndexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_own_ZNK9QTreeView15selectedIndexesEv(
    const QTreeView *self) {
  return new QList<QModelIndex>(
      static_cast<const OwnQTreeView *>(self)->OwnQTreeView::selectedIndexes());
}

#endif  // QT_CONFIG(treeview)
#endif  // QT_CONFIG(treeview)
