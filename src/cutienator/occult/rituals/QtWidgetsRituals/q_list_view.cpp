//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qlistview.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(listview)
#if QT_CONFIG(listview)
#include <QtWidgets/qlistview.h>
#include <QtCore/qstring.h>
#include <QtCore/qsize.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
#endif
#include <QtGui/qregion.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QListView may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQListView : QListView {
  using QListView::event;
  using QListView::scrollContentsBy;
  using QListView::dataChanged;
  using QListView::rowsInserted;
  using QListView::rowsAboutToBeRemoved;
  using QListView::mouseMoveEvent;
  using QListView::mouseReleaseEvent;
  using QListView::wheelEvent;
  using QListView::timerEvent;
  using QListView::resizeEvent;
  using QListView::dragMoveEvent;
  using QListView::dragLeaveEvent;
  using QListView::dropEvent;
  using QListView::startDrag;
  using QListView::initViewItemOption;
  using QListView::paintEvent;
  using QListView::horizontalOffset;
  using QListView::verticalOffset;
  using QListView::moveCursor;
  using QListView::setSelection;
  using QListView::visualRegionForSelection;
  using QListView::selectedIndexes;
  using QListView::updateGeometries;
  using QListView::isIndexHidden;
  using QListView::selectionChanged;
  using QListView::currentChanged;
  using QListView::viewportSizeHint;
};

//  A QListView that Python can take functions over in. Every QListView
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QRect * (*CuteQListViewCall0)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall1)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QModelIndex * (*CuteQListViewCall2)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall3)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall4)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall5)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
typedef bool (*CuteQListViewCall6)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall7)(const void *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall8)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall9)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall10)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall11)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall12)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall13)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall14)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall15)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall16)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall17)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall18)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall19)(const void *, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall20)(const void *, QStyleOptionViewItem *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall21)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef int (*CuteQListViewCall22)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef int (*CuteQListViewCall23)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QModelIndex * (*CuteQListViewCall24)(const void *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall25)(const void *, const QRect *, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QRegion * (*CuteQListViewCall26)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QList<QModelIndex> * (*CuteQListViewCall27)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall28)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef bool (*CuteQListViewCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall30)(const void *, const QItemSelection *, const QItemSelection *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListViewCall31)(const void *, const QModelIndex *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
typedef const QSize * (*CuteQListViewCall32)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall33)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall34)(const void *, QItemSelectionModel *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall35)(const void *, const QString *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQListViewCall36)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQListViewCall37)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void * (*CuteQListViewCall38)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef const QVariant * (*CuteQListViewCall39)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall40)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall41)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall42)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall43)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall44)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall45)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall46)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall47)(const void *, QWidget *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall48)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall49)(const void *, QObject *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListViewCall50)(const void *, const QModelIndex *, int, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQListViewCall51)(const void *, const QModelIndex *, const QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListViewCall52)(const void *, bool, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListViewCall53)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall54)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall55)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall56)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall57)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall58)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall59)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListViewCall60)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListViewCall61)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQListViewCall62)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQListViewCall63)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQListViewCall64)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(scrollarea)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQListViewCall65)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQListViewCall66)(const void *, QEvent *, int *);
typedef void (*CuteQListViewCall67)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQListViewCall68)(const void *, int *);
typedef void (*CuteQListViewCall69)(const void *, bool, int *);
typedef int (*CuteQListViewCall70)(const void *, int, int *);
typedef bool (*CuteQListViewCall71)(const void *, int *);
typedef void * (*CuteQListViewCall72)(const void *, int *);
typedef void (*CuteQListViewCall73)(const void *, QKeyEvent *, int *);
typedef void (*CuteQListViewCall74)(const void *, QEnterEvent *, int *);
typedef void (*CuteQListViewCall75)(const void *, QEvent *, int *);
typedef void (*CuteQListViewCall76)(const void *, QMoveEvent *, int *);
typedef void (*CuteQListViewCall77)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQListViewCall78)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQListViewCall79)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
typedef void (*CuteQListViewCall80)(const void *, QShowEvent *, int *);
typedef void (*CuteQListViewCall81)(const void *, QHideEvent *, int *);
typedef bool (*CuteQListViewCall82)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQListViewCall83)(const void *, int, int *);
typedef void (*CuteQListViewCall84)(const void *, QPainter *, int *);
typedef void * (*CuteQListViewCall85)(const void *, QPoint *, int *);
typedef void * (*CuteQListViewCall86)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListViewCall87)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListViewCall88)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListViewCall89)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListViewCall90)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQListView : public QListView {
public:
  using QListView::QListView;
  void *taken[91] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView10visualRectERK11QModelIndex")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8scrollToERK11QModelIndexNS_10ScrollHintE")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView7indexAtERK6QPoint")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView13doItemsLayoutEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView5resetEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setRootIndexERK11QModelIndex")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea16scrollContentsByEii")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11dataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12rowsInsertedERK11QModelIndexii")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView20rowsAboutToBeRemovedERK11QModelIndexii")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9startDragE6QFlagsIN2Qt10DropActionEE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView18initViewItemOptionEP20QStyleOptionViewItem")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16horizontalOffsetEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14verticalOffsetEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10moveCursorENS_12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView24visualRegionForSelectionERK14QItemSelection")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView15selectedIndexesEv")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateGeometriesEv")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView13isIndexHiddenERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16selectionChangedERK14QItemSelectionS2_")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14currentChangedERK11QModelIndexS2_")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK19QAbstractScrollArea16viewportSizeHintEv")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8setModelEP18QAbstractItemModel")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView17setSelectionModelEP19QItemSelectionModel")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14keyboardSearchERK7QString")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14sizeHintForRowEi")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView17sizeHintForColumnEi")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView20itemDelegateForIndexERK11QModelIndex")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9selectAllEv")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateEditorDataEv")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView22updateEditorGeometriesEv")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView23verticalScrollbarActionEi")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView25horizontalScrollbarActionEi")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView29verticalScrollbarValueChangedEi")) {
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
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13viewportEventEP6QEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[60] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[61] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[62] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[63] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13setupViewportEP7QWidget")) {
      taken[64] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[65] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[66] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[67] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[68] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[69] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[70] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[71] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[72] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[73] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[74] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[75] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[76] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[77] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[78] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[79] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[80] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[81] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[82] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[83] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[84] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[85] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[86] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[87] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[88] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[89] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[90] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  QRect QListView::visualRect(const QModelIndex &index) const
  QRect visualRect(const QModelIndex &index) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQListViewCall0 cuteCall = reinterpret_cast<CuteQListViewCall0>(taken[0]);
      const QRect * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListView::visualRect(index);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::scrollTo(const QModelIndex &index, ScrollHint hint)
  void scrollTo(
      const QModelIndex &index,
      QAbstractItemView::ScrollHint hint) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQListViewCall1 cuteCall = reinterpret_cast<CuteQListViewCall1>(taken[1]);
      cuteCall(this, &index, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::scrollTo(index, hint);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  QModelIndex QListView::indexAt(const QPoint &p) const
  QModelIndex indexAt(const QPoint &p) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQListViewCall2 cuteCall = reinterpret_cast<CuteQListViewCall2>(taken[2]);
      const QModelIndex * cuteGiven = cuteCall(this, &p, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListView::indexAt(p);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::doItemsLayout()
  void doItemsLayout() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQListViewCall3 cuteCall = reinterpret_cast<CuteQListViewCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::doItemsLayout();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::reset()
  void reset() override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQListViewCall4 cuteCall = reinterpret_cast<CuteQListViewCall4>(taken[4]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::reset();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::setRootIndex(const QModelIndex &index)
  void setRootIndex(const QModelIndex &index) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQListViewCall5 cuteCall = reinterpret_cast<CuteQListViewCall5>(taken[5]);
      cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::setRootIndex(index);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
  //  bool QListView::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQListViewCall6 cuteCall = reinterpret_cast<CuteQListViewCall6>(taken[6]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListView::event(e);
  }
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
  //  void QListView::scrollContentsBy(int dx, int dy)
  void scrollContentsBy(int dx, int dy) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQListViewCall7 cuteCall = reinterpret_cast<CuteQListViewCall7>(taken[7]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::scrollContentsBy(dx, dy);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::dataChanged(const QModelIndex &topLeft, const
  //      QModelIndex &bottomRight, const QList<int> &roles)
  void dataChanged(
      const QModelIndex &topLeft,
      const QModelIndex &bottomRight,
      const QList<int> &roles) override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQListViewCall8 cuteCall = reinterpret_cast<CuteQListViewCall8>(taken[8]);
      cuteCall(this, &topLeft, &bottomRight, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::dataChanged(topLeft, bottomRight, roles);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::rowsInserted(const QModelIndex &parent, int start,
  //      int end)
  void rowsInserted(const QModelIndex &parent, int start, int end) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQListViewCall9 cuteCall = reinterpret_cast<CuteQListViewCall9>(taken[9]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::rowsInserted(parent, start, end);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::rowsAboutToBeRemoved(const QModelIndex &parent, int
  //      start, int end)
  void rowsAboutToBeRemoved(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQListViewCall10 cuteCall = reinterpret_cast<CuteQListViewCall10>(taken[10]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::rowsAboutToBeRemoved(parent, start, end);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(listview)
  //  void QListView::mouseMoveEvent(QMouseEvent *e)
  void mouseMoveEvent(QMouseEvent *e) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQListViewCall11 cuteCall = reinterpret_cast<CuteQListViewCall11>(taken[11]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::mouseMoveEvent(e);
  }
#endif  // QT_CONFIG(listview)

#if QT_CONFIG(listview)
  //  void QListView::mouseReleaseEvent(QMouseEvent *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQListViewCall12 cuteCall = reinterpret_cast<CuteQListViewCall12>(taken[12]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::mouseReleaseEvent(e);
  }
#endif  // QT_CONFIG(listview)

#if QT_CONFIG(wheelevent)
#if QT_CONFIG(listview)
  //  void QListView::wheelEvent(QWheelEvent *e)
  void wheelEvent(QWheelEvent *e) override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQListViewCall13 cuteCall = reinterpret_cast<CuteQListViewCall13>(taken[13]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::wheelEvent(e);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(wheelevent)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
  //  void QListView::timerEvent(QTimerEvent *e)
  void timerEvent(QTimerEvent *e) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQListViewCall14 cuteCall = reinterpret_cast<CuteQListViewCall14>(taken[14]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::timerEvent(e);
  }
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(listview)
  //  void QListView::resizeEvent(QResizeEvent *e)
  void resizeEvent(QResizeEvent *e) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQListViewCall15 cuteCall = reinterpret_cast<CuteQListViewCall15>(taken[15]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::resizeEvent(e);
  }
#endif  // QT_CONFIG(listview)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
  //  void QListView::dragMoveEvent(QDragMoveEvent *e)
  void dragMoveEvent(QDragMoveEvent *e) override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQListViewCall16 cuteCall = reinterpret_cast<CuteQListViewCall16>(taken[16]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::dragMoveEvent(e);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
  //  void QListView::dragLeaveEvent(QDragLeaveEvent *e)
  void dragLeaveEvent(QDragLeaveEvent *e) override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQListViewCall17 cuteCall = reinterpret_cast<CuteQListViewCall17>(taken[17]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::dragLeaveEvent(e);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
  //  void QListView::dropEvent(QDropEvent *e)
  void dropEvent(QDropEvent *e) override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQListViewCall18 cuteCall = reinterpret_cast<CuteQListViewCall18>(taken[18]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::dropEvent(e);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
  //  void QListView::startDrag(Qt::DropActions supportedActions)
  void startDrag(Qt::DropActions supportedActions) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQListViewCall19 cuteCall = reinterpret_cast<CuteQListViewCall19>(taken[19]);
      cuteCall(this, static_cast<int>(supportedActions.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::startDrag(supportedActions);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::initViewItemOption(QStyleOptionViewItem *option)
  //      const
  void initViewItemOption(QStyleOptionViewItem *option) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQListViewCall20 cuteCall = reinterpret_cast<CuteQListViewCall20>(taken[20]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::initViewItemOption(option);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(listview)
  //  void QListView::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQListViewCall21 cuteCall = reinterpret_cast<CuteQListViewCall21>(taken[21]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::paintEvent(e);
  }
#endif  // QT_CONFIG(listview)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  int QListView::horizontalOffset() const
  int horizontalOffset() const override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQListViewCall22 cuteCall = reinterpret_cast<CuteQListViewCall22>(taken[22]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListView::horizontalOffset();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  int QListView::verticalOffset() const
  int verticalOffset() const override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQListViewCall23 cuteCall = reinterpret_cast<CuteQListViewCall23>(taken[23]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListView::verticalOffset();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  QModelIndex QListView::moveCursor(CursorAction cursorAction,
  //      Qt::KeyboardModifiers modifiers)
  QModelIndex moveCursor(
      QAbstractItemView::CursorAction cursorAction,
      Qt::KeyboardModifiers modifiers) override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQListViewCall24 cuteCall = reinterpret_cast<CuteQListViewCall24>(taken[24]);
      const QModelIndex * cuteGiven = cuteCall(this, static_cast<int>(cursorAction), static_cast<int>(modifiers.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListView::moveCursor(cursorAction, modifiers);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::setSelection(const QRect &rect,
  //      QItemSelectionModel::SelectionFlags command)
  void setSelection(
      const QRect &rect,
      QItemSelectionModel::SelectionFlags command) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQListViewCall25 cuteCall = reinterpret_cast<CuteQListViewCall25>(taken[25]);
      cuteCall(this, &rect, static_cast<int>(command.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::setSelection(rect, command);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  QRegion QListView::visualRegionForSelection(const QItemSelection
  //      &selection) const
  QRegion visualRegionForSelection(
      const QItemSelection &selection) const override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQListViewCall26 cuteCall = reinterpret_cast<CuteQListViewCall26>(taken[26]);
      const QRegion * cuteGiven = cuteCall(this, &selection, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListView::visualRegionForSelection(selection);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  QModelIndexList QListView::selectedIndexes() const
  QModelIndexList selectedIndexes() const override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQListViewCall27 cuteCall = reinterpret_cast<CuteQListViewCall27>(taken[27]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListView::selectedIndexes();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::updateGeometries()
  void updateGeometries() override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQListViewCall28 cuteCall = reinterpret_cast<CuteQListViewCall28>(taken[28]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::updateGeometries();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  bool QListView::isIndexHidden(const QModelIndex &index) const
  bool isIndexHidden(const QModelIndex &index) const override {
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQListViewCall29 cuteCall = reinterpret_cast<CuteQListViewCall29>(taken[29]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListView::isIndexHidden(index);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::selectionChanged(const QItemSelection &selected,
  //      const QItemSelection &deselected)
  void selectionChanged(
      const QItemSelection &selected,
      const QItemSelection &deselected) override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQListViewCall30 cuteCall = reinterpret_cast<CuteQListViewCall30>(taken[30]);
      cuteCall(this, &selected, &deselected, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::selectionChanged(selected, deselected);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  void QListView::currentChanged(const QModelIndex &current, const
  //      QModelIndex &previous)
  void currentChanged(
      const QModelIndex &current,
      const QModelIndex &previous) override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQListViewCall31 cuteCall = reinterpret_cast<CuteQListViewCall31>(taken[31]);
      cuteCall(this, &current, &previous, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::currentChanged(current, previous);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
  //  QSize QListView::viewportSizeHint() const
  QSize viewportSizeHint() const override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQListViewCall32 cuteCall = reinterpret_cast<CuteQListViewCall32>(taken[32]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListView::viewportSizeHint();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::setModel(QAbstractItemModel *model)
  void setModel(QAbstractItemModel *model) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQListViewCall33 cuteCall = reinterpret_cast<CuteQListViewCall33>(taken[33]);
      cuteCall(this, model, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::setModel(model);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::setSelectionModel(QItemSelectionModel
  //      *selectionModel)
  void setSelectionModel(QItemSelectionModel *selectionModel) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQListViewCall34 cuteCall = reinterpret_cast<CuteQListViewCall34>(taken[34]);
      cuteCall(this, selectionModel, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::setSelectionModel(selectionModel);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::keyboardSearch(const QString &search)
  void keyboardSearch(const QString &search) override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQListViewCall35 cuteCall = reinterpret_cast<CuteQListViewCall35>(taken[35]);
      cuteCall(this, &search, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::keyboardSearch(search);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  int QAbstractItemView::sizeHintForRow(int row) const
  int sizeHintForRow(int row) const override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQListViewCall36 cuteCall = reinterpret_cast<CuteQListViewCall36>(taken[36]);
      int cuteGiven = cuteCall(this, row, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::sizeHintForRow(row);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  int QAbstractItemView::sizeHintForColumn(int column) const
  int sizeHintForColumn(int column) const override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQListViewCall37 cuteCall = reinterpret_cast<CuteQListViewCall37>(taken[37]);
      int cuteGiven = cuteCall(this, column, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::sizeHintForColumn(column);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  QAbstractItemDelegate *QAbstractItemView::itemDelegateForIndex(const
  //      QModelIndex &index) const
  QAbstractItemDelegate *itemDelegateForIndex(
      const QModelIndex &index) const override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQListViewCall38 cuteCall = reinterpret_cast<CuteQListViewCall38>(taken[38]);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQListViewCall39 cuteCall = reinterpret_cast<CuteQListViewCall39>(taken[39]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemView::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::selectAll()
  void selectAll() override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQListViewCall40 cuteCall = reinterpret_cast<CuteQListViewCall40>(taken[40]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::selectAll();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorData()
  void updateEditorData() override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQListViewCall41 cuteCall = reinterpret_cast<CuteQListViewCall41>(taken[41]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorData();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorGeometries()
  void updateEditorGeometries() override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQListViewCall42 cuteCall = reinterpret_cast<CuteQListViewCall42>(taken[42]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorGeometries();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::verticalScrollbarAction(int action)
  void verticalScrollbarAction(int action) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQListViewCall43 cuteCall = reinterpret_cast<CuteQListViewCall43>(taken[43]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::verticalScrollbarAction(action);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::horizontalScrollbarAction(int action)
  void horizontalScrollbarAction(int action) override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQListViewCall44 cuteCall = reinterpret_cast<CuteQListViewCall44>(taken[44]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::horizontalScrollbarAction(action);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::verticalScrollbarValueChanged(int value)
  void verticalScrollbarValueChanged(int value) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQListViewCall45 cuteCall = reinterpret_cast<CuteQListViewCall45>(taken[45]);
      cuteCall(this, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::verticalScrollbarValueChanged(value);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::horizontalScrollbarValueChanged(int value)
  void horizontalScrollbarValueChanged(int value) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQListViewCall46 cuteCall = reinterpret_cast<CuteQListViewCall46>(taken[46]);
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
      CuteQListViewCall47 cuteCall = reinterpret_cast<CuteQListViewCall47>(taken[47]);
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
      CuteQListViewCall48 cuteCall = reinterpret_cast<CuteQListViewCall48>(taken[48]);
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
      CuteQListViewCall49 cuteCall = reinterpret_cast<CuteQListViewCall49>(taken[49]);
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
      CuteQListViewCall50 cuteCall = reinterpret_cast<CuteQListViewCall50>(taken[50]);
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
      CuteQListViewCall51 cuteCall = reinterpret_cast<CuteQListViewCall51>(taken[51]);
      int cuteGiven = cuteCall(this, &index, event, &cuteHandled);
      if (cuteHandled) return QFlags<QItemSelectionModel::SelectionFlag>::fromInt(cuteGiven);
    }
    return QAbstractItemView::selectionCommand(index, event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQListViewCall52 cuteCall = reinterpret_cast<CuteQListViewCall52>(taken[52]);
      bool cuteGiven = cuteCall(this, next, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::focusNextPrevChild(next);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::viewportEvent(QEvent *event)
  bool viewportEvent(QEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQListViewCall53 cuteCall = reinterpret_cast<CuteQListViewCall53>(taken[53]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::viewportEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mousePressEvent(QMouseEvent *event)
  void mousePressEvent(QMouseEvent *event) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQListViewCall54 cuteCall = reinterpret_cast<CuteQListViewCall54>(taken[54]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mousePressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQListViewCall55 cuteCall = reinterpret_cast<CuteQListViewCall55>(taken[55]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mouseDoubleClickEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::dragEnterEvent(QDragEnterEvent *event)
  void dragEnterEvent(QDragEnterEvent *event) override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQListViewCall56 cuteCall = reinterpret_cast<CuteQListViewCall56>(taken[56]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQListViewCall57 cuteCall = reinterpret_cast<CuteQListViewCall57>(taken[57]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusInEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQListViewCall58 cuteCall = reinterpret_cast<CuteQListViewCall58>(taken[58]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusOutEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQListViewCall59 cuteCall = reinterpret_cast<CuteQListViewCall59>(taken[59]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::keyPressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQListViewCall60 cuteCall = reinterpret_cast<CuteQListViewCall60>(taken[60]);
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
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQListViewCall61 cuteCall = reinterpret_cast<CuteQListViewCall61>(taken[61]);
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
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQListViewCall62 cuteCall = reinterpret_cast<CuteQListViewCall62>(taken[62]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::minimumSizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::sizeHint() const
  QSize sizeHint() const override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteQListViewCall63 cuteCall = reinterpret_cast<CuteQListViewCall63>(taken[63]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::sizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::setupViewport(QWidget *viewport)
  void setupViewport(QWidget *viewport) override {
    if (taken[64]) {
      int cuteHandled = 0;
      CuteQListViewCall64 cuteCall = reinterpret_cast<CuteQListViewCall64>(taken[64]);
      cuteCall(this, viewport, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::setupViewport(viewport);
  }
#endif  // QT_CONFIG(scrollarea)

#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::contextMenuEvent(QContextMenuEvent *a0)
  void contextMenuEvent(QContextMenuEvent *a0) override {
    if (taken[65]) {
      int cuteHandled = 0;
      CuteQListViewCall65 cuteCall = reinterpret_cast<CuteQListViewCall65>(taken[65]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::contextMenuEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)

  //  void QFrame::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[66]) {
      int cuteHandled = 0;
      CuteQListViewCall66 cuteCall = reinterpret_cast<CuteQListViewCall66>(taken[66]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::changeEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[67]) {
      int cuteHandled = 0;
      CuteQListViewCall67 cuteCall = reinterpret_cast<CuteQListViewCall67>(taken[67]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[68]) {
      int cuteHandled = 0;
      CuteQListViewCall68 cuteCall = reinterpret_cast<CuteQListViewCall68>(taken[68]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[69]) {
      int cuteHandled = 0;
      CuteQListViewCall69 cuteCall = reinterpret_cast<CuteQListViewCall69>(taken[69]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[70]) {
      int cuteHandled = 0;
      CuteQListViewCall70 cuteCall = reinterpret_cast<CuteQListViewCall70>(taken[70]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[71]) {
      int cuteHandled = 0;
      CuteQListViewCall71 cuteCall = reinterpret_cast<CuteQListViewCall71>(taken[71]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[72]) {
      int cuteHandled = 0;
      CuteQListViewCall72 cuteCall = reinterpret_cast<CuteQListViewCall72>(taken[72]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[73]) {
      int cuteHandled = 0;
      CuteQListViewCall73 cuteCall = reinterpret_cast<CuteQListViewCall73>(taken[73]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[74]) {
      int cuteHandled = 0;
      CuteQListViewCall74 cuteCall = reinterpret_cast<CuteQListViewCall74>(taken[74]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[75]) {
      int cuteHandled = 0;
      CuteQListViewCall75 cuteCall = reinterpret_cast<CuteQListViewCall75>(taken[75]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[76]) {
      int cuteHandled = 0;
      CuteQListViewCall76 cuteCall = reinterpret_cast<CuteQListViewCall76>(taken[76]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[77]) {
      int cuteHandled = 0;
      CuteQListViewCall77 cuteCall = reinterpret_cast<CuteQListViewCall77>(taken[77]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[78]) {
      int cuteHandled = 0;
      CuteQListViewCall78 cuteCall = reinterpret_cast<CuteQListViewCall78>(taken[78]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[79]) {
      int cuteHandled = 0;
      CuteQListViewCall79 cuteCall = reinterpret_cast<CuteQListViewCall79>(taken[79]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[80]) {
      int cuteHandled = 0;
      CuteQListViewCall80 cuteCall = reinterpret_cast<CuteQListViewCall80>(taken[80]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[81]) {
      int cuteHandled = 0;
      CuteQListViewCall81 cuteCall = reinterpret_cast<CuteQListViewCall81>(taken[81]);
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
    if (taken[82]) {
      int cuteHandled = 0;
      CuteQListViewCall82 cuteCall = reinterpret_cast<CuteQListViewCall82>(taken[82]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[83]) {
      int cuteHandled = 0;
      CuteQListViewCall83 cuteCall = reinterpret_cast<CuteQListViewCall83>(taken[83]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[84]) {
      int cuteHandled = 0;
      CuteQListViewCall84 cuteCall = reinterpret_cast<CuteQListViewCall84>(taken[84]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[85]) {
      int cuteHandled = 0;
      CuteQListViewCall85 cuteCall = reinterpret_cast<CuteQListViewCall85>(taken[85]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[86]) {
      int cuteHandled = 0;
      CuteQListViewCall86 cuteCall = reinterpret_cast<CuteQListViewCall86>(taken[86]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[87]) {
      int cuteHandled = 0;
      CuteQListViewCall87 cuteCall = reinterpret_cast<CuteQListViewCall87>(taken[87]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[88]) {
      int cuteHandled = 0;
      CuteQListViewCall88 cuteCall = reinterpret_cast<CuteQListViewCall88>(taken[88]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[89]) {
      int cuteHandled = 0;
      CuteQListViewCall89 cuteCall = reinterpret_cast<CuteQListViewCall89>(taken[89]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[90]) {
      int cuteHandled = 0;
      CuteQListViewCall90 cuteCall = reinterpret_cast<CuteQListViewCall90>(taken[90]);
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
    return cuteClassMeta ? cuteClassMeta : QListView::metaObject();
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
    return QListView::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QListView::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK9QListView10metaObjectEv(
    const QListView *self) {
  return self->metaObject();
}

//  void *QListView::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN9QListView11qt_metacastEPKc(QListView *self, const char *a0) {
  return self->qt_metacast(a0);
}

//  int QListView::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN9QListView11qt_metacallEN11QMetaObject4CallEiPPv(
    QListView *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QListView::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN9QListView2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QListView::tr(s, c, n));
}

//  QListView::QListView(QWidget *parent)
extern "C" Q_DECL_EXPORT
QListView *ritual_ZN9QListViewC1EP7QWidget(QWidget *parent) {
  return new CuteQListView(parent);
}

//  QListView::~QListView()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListViewD1Ev(QListView *self) {
  delete self;
}

//  void QListView::setMovement(Movement movement)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView11setMovementENS_8MovementE(
    QListView *self,
    QListView::Movement movement) {
  self->setMovement(movement);
}

//  Movement QListView::movement() const
extern "C" Q_DECL_EXPORT
QListView::Movement ritual_ZNK9QListView8movementEv(const QListView *self) {
  return self->movement();
}

//  void QListView::setFlow(Flow flow)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView7setFlowENS_4FlowE(
    QListView *self,
    QListView::Flow flow) {
  self->setFlow(flow);
}

//  Flow QListView::flow() const
extern "C" Q_DECL_EXPORT
QListView::Flow ritual_ZNK9QListView4flowEv(const QListView *self) {
  return self->flow();
}

//  void QListView::setWrapping(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView11setWrappingEb(QListView *self, bool enable) {
  self->setWrapping(enable);
}

//  bool QListView::isWrapping() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QListView10isWrappingEv(const QListView *self) {
  return self->isWrapping();
}

//  void QListView::setResizeMode(ResizeMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView13setResizeModeENS_10ResizeModeE(
    QListView *self,
    QListView::ResizeMode mode) {
  self->setResizeMode(mode);
}

//  ResizeMode QListView::resizeMode() const
extern "C" Q_DECL_EXPORT
QListView::ResizeMode ritual_ZNK9QListView10resizeModeEv(
    const QListView *self) {
  return self->resizeMode();
}

//  void QListView::setLayoutMode(LayoutMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView13setLayoutModeENS_10LayoutModeE(
    QListView *self,
    QListView::LayoutMode mode) {
  self->setLayoutMode(mode);
}

//  LayoutMode QListView::layoutMode() const
extern "C" Q_DECL_EXPORT
QListView::LayoutMode ritual_ZNK9QListView10layoutModeEv(
    const QListView *self) {
  return self->layoutMode();
}

//  void QListView::setSpacing(int space)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView10setSpacingEi(QListView *self, int space) {
  self->setSpacing(space);
}

//  int QListView::spacing() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QListView7spacingEv(const QListView *self) {
  return self->spacing();
}

//  void QListView::setBatchSize(int batchSize)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView12setBatchSizeEi(QListView *self, int batchSize) {
  self->setBatchSize(batchSize);
}

//  int QListView::batchSize() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QListView9batchSizeEv(const QListView *self) {
  return self->batchSize();
}

//  void QListView::setGridSize(const QSize &size)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView11setGridSizeERK5QSize(
    QListView *self,
    const QSize *size) {
  self->setGridSize(*size);
}

//  QSize QListView::gridSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9QListView8gridSizeEv(const QListView *self) {
  return new QSize(self->gridSize());
}

//  void QListView::setViewMode(ViewMode mode)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView11setViewModeENS_8ViewModeE(
    QListView *self,
    QListView::ViewMode mode) {
  self->setViewMode(mode);
}

//  ViewMode QListView::viewMode() const
extern "C" Q_DECL_EXPORT
QListView::ViewMode ritual_ZNK9QListView8viewModeEv(const QListView *self) {
  return self->viewMode();
}

//  void QListView::clearPropertyFlags()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView18clearPropertyFlagsEv(QListView *self) {
  self->clearPropertyFlags();
}

//  bool QListView::isRowHidden(int row) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QListView11isRowHiddenEi(const QListView *self, int row) {
  return self->isRowHidden(row);
}

//  void QListView::setRowHidden(int row, bool hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView12setRowHiddenEib(
    QListView *self,
    int row,
    bool hide) {
  self->setRowHidden(row, hide);
}

//  void QListView::setModelColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView14setModelColumnEi(QListView *self, int column) {
  self->setModelColumn(column);
}

//  int QListView::modelColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QListView11modelColumnEv(const QListView *self) {
  return self->modelColumn();
}

//  void QListView::setUniformItemSizes(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView19setUniformItemSizesEb(
    QListView *self,
    bool enable) {
  self->setUniformItemSizes(enable);
}

//  bool QListView::uniformItemSizes() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QListView16uniformItemSizesEv(const QListView *self) {
  return self->uniformItemSizes();
}

//  void QListView::setWordWrap(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView11setWordWrapEb(QListView *self, bool on) {
  self->setWordWrap(on);
}

//  bool QListView::wordWrap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QListView8wordWrapEv(const QListView *self) {
  return self->wordWrap();
}

//  void QListView::setSelectionRectVisible(bool show)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView23setSelectionRectVisibleEb(
    QListView *self,
    bool show) {
  self->setSelectionRectVisible(show);
}

//  bool QListView::isSelectionRectVisible() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QListView22isSelectionRectVisibleEv(const QListView *self) {
  return self->isSelectionRectVisible();
}

//  void QListView::setItemAlignment(Qt::Alignment alignment)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView16setItemAlignmentE6QFlagsIN2Qt13AlignmentFlagEE(
    QListView *self,
    int alignment) {
  self->setItemAlignment(QFlags<Qt::AlignmentFlag>::fromInt(alignment));
}

//  Qt::Alignment QListView::itemAlignment() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QListView13itemAlignmentEv(const QListView *self) {
  return static_cast<int>(self->itemAlignment().toInt());
}

//  QRect QListView::visualRect(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK9QListView10visualRectERK11QModelIndex(
    const QListView *self,
    const QModelIndex *index) {
  return new QRect(self->visualRect(*index));
}

//  void QListView::scrollTo(const QModelIndex &index, ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView8scrollToERK11QModelIndexN17QAbstractItemView10ScrollHintE(
    QListView *self,
    const QModelIndex *index,
    QAbstractItemView::ScrollHint hint) {
  self->scrollTo(*index, hint);
}

//  QModelIndex QListView::indexAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK9QListView7indexAtERK6QPoint(
    const QListView *self,
    const QPoint *p) {
  return new QModelIndex(self->indexAt(*p));
}

//  void QListView::doItemsLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView13doItemsLayoutEv(QListView *self) {
  self->doItemsLayout();
}

//  void QListView::reset()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView5resetEv(QListView *self) {
  self->reset();
}

//  void QListView::setRootIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView12setRootIndexERK11QModelIndex(
    QListView *self,
    const QModelIndex *index) {
  self->setRootIndex(*index);
}

//  void QListView::indexesMoved(const QModelIndexList &indexes)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView12indexesMovedERK5QListI11QModelIndexE(
    QListView *self,
    const QList<QModelIndex> *indexes) {
  self->indexesMoved(*indexes);
}

//  QListView::QListView(QListViewPrivate &a0, QWidget *parent)
extern "C" Q_DECL_EXPORT
QListView *ritual_ZN9QListViewC1ER16QListViewPrivateP7QWidget(
    QListViewPrivate *a0,
    QWidget *parent) {
  return new CuteQListView(*a0, parent);
}

//  bool QListView::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN9QListView5eventEP6QEvent(QListView *self, QEvent *e) {
  return self->event(e);
}

//  void QListView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView16scrollContentsByEii(
    QListView *self,
    int dx,
    int dy) {
  self->scrollContentsBy(dx, dy);
}

//  void QListView::resizeContents(int width, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView14resizeContentsEii(
    QListView *self,
    int width,
    int height) {
  self->resizeContents(width, height);
}

//  QSize QListView::contentsSize() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9QListView12contentsSizeEv(const QListView *self) {
  return new QSize(self->contentsSize());
}

//  void QListView::dataChanged(const QModelIndex &topLeft, const QModelIndex
//      &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView11dataChangedERK11QModelIndexS2_RK5QListIiE(
    QListView *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  self->dataChanged(*topLeft, *bottomRight, *roles);
}

//  void QListView::rowsInserted(const QModelIndex &parent, int start, int
//      end)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView12rowsInsertedERK11QModelIndexii(
    QListView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->rowsInserted(*parent, start, end);
}

//  void QListView::rowsAboutToBeRemoved(const QModelIndex &parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView20rowsAboutToBeRemovedERK11QModelIndexii(
    QListView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  self->rowsAboutToBeRemoved(*parent, start, end);
}

//  void QListView::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView14mouseMoveEventEP11QMouseEvent(
    QListView *self,
    QMouseEvent *e) {
  self->mouseMoveEvent(e);
}

//  void QListView::mouseReleaseEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView17mouseReleaseEventEP11QMouseEvent(
    QListView *self,
    QMouseEvent *e) {
  self->mouseReleaseEvent(e);
}

#if QT_CONFIG(wheelevent)
//  void QListView::wheelEvent(QWheelEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView10wheelEventEP11QWheelEvent(
    QListView *self,
    QWheelEvent *e) {
  self->wheelEvent(e);
}
#endif  // QT_CONFIG(wheelevent)

//  void QListView::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView10timerEventEP11QTimerEvent(
    QListView *self,
    QTimerEvent *e) {
  self->timerEvent(e);
}

//  void QListView::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView11resizeEventEP12QResizeEvent(
    QListView *self,
    QResizeEvent *e) {
  self->resizeEvent(e);
}

#if QT_CONFIG(draganddrop)
//  void QListView::dragMoveEvent(QDragMoveEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView13dragMoveEventEP14QDragMoveEvent(
    QListView *self,
    QDragMoveEvent *e) {
  self->dragMoveEvent(e);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QListView::dragLeaveEvent(QDragLeaveEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView14dragLeaveEventEP15QDragLeaveEvent(
    QListView *self,
    QDragLeaveEvent *e) {
  self->dragLeaveEvent(e);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QListView::dropEvent(QDropEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView9dropEventEP10QDropEvent(
    QListView *self,
    QDropEvent *e) {
  self->dropEvent(e);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QListView::startDrag(Qt::DropActions supportedActions)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView9startDragE6QFlagsIN2Qt10DropActionEE(
    QListView *self,
    int supportedActions) {
  self->startDrag(QFlags<Qt::DropAction>::fromInt(supportedActions));
}
#endif  // QT_CONFIG(draganddrop)

//  void QListView::initViewItemOption(QStyleOptionViewItem *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK9QListView18initViewItemOptionEP20QStyleOptionViewItem(
    const QListView *self,
    QStyleOptionViewItem *option) {
  self->initViewItemOption(option);
}

//  void QListView::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView10paintEventEP11QPaintEvent(
    QListView *self,
    QPaintEvent *e) {
  self->paintEvent(e);
}

//  int QListView::horizontalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QListView16horizontalOffsetEv(const QListView *self) {
  return self->horizontalOffset();
}

//  int QListView::verticalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QListView14verticalOffsetEv(const QListView *self) {
  return self->verticalOffset();
}

//  QModelIndex QListView::moveCursor(CursorAction cursorAction,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN9QListView10moveCursorEN17QAbstractItemView12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE(
    QListView *self,
    QAbstractItemView::CursorAction cursorAction,
    int modifiers) {
  return new QModelIndex(
      self->moveCursor(
          cursorAction,
          QFlags<Qt::KeyboardModifier>::fromInt(modifiers)));
}

//  QRect QListView::rectForIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK9QListView12rectForIndexERK11QModelIndex(
    const QListView *self,
    const QModelIndex *index) {
  return new QRect(self->rectForIndex(*index));
}

//  void QListView::setPositionForIndex(const QPoint &position, const
//      QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView19setPositionForIndexERK6QPointRK11QModelIndex(
    QListView *self,
    const QPoint *position,
    const QModelIndex *index) {
  self->setPositionForIndex(*position, *index);
}

//  void QListView::setSelection(const QRect &rect,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QListView *self,
    const QRect *rect,
    int command) {
  self->setSelection(
      *rect,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  QRegion QListView::visualRegionForSelection(const QItemSelection
//      &selection) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK9QListView24visualRegionForSelectionERK14QItemSelection(
    const QListView *self,
    const QItemSelection *selection) {
  return new QRegion(self->visualRegionForSelection(*selection));
}

//  QModelIndexList QListView::selectedIndexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK9QListView15selectedIndexesEv(
    const QListView *self) {
  return new QList<QModelIndex>(self->selectedIndexes());
}

//  void QListView::updateGeometries()
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView16updateGeometriesEv(QListView *self) {
  self->updateGeometries();
}

//  bool QListView::isIndexHidden(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK9QListView13isIndexHiddenERK11QModelIndex(
    const QListView *self,
    const QModelIndex *index) {
  return self->isIndexHidden(*index);
}

//  void QListView::selectionChanged(const QItemSelection &selected, const
//      QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView16selectionChangedERK14QItemSelectionS2_(
    QListView *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  self->selectionChanged(*selected, *deselected);
}

//  void QListView::currentChanged(const QModelIndex &current, const
//      QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN9QListView14currentChangedERK11QModelIndexS2_(
    QListView *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  self->currentChanged(*current, *previous);
}

//  QSize QListView::viewportSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK9QListView16viewportSizeHintEv(const QListView *self) {
  return new QSize(self->viewportSizeHint());
}

//  int QListView::visualIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK9QListView11visualIndexERK11QModelIndex(
    const QListView *self,
    const QModelIndex *index) {
  return self->visualIndex(*index);
}

//  QListViewPrivate *QListView::d_func()
extern "C" Q_DECL_EXPORT
QListViewPrivate *ritual_ZN9QListView6d_funcEv(QListView *self) {
  return self->d_func();
}

//  const QListViewPrivate *QListView::d_func() const
extern "C" Q_DECL_EXPORT
const QListViewPrivate *ritual_ZNK9QListView6d_funcEv(
    const QListView *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQListView, for the function named by the
//      key
extern "C" Q_DECL_EXPORT
bool ritual_take_QListView(QListView *self, const char *key, void *call) {
  return static_cast<CuteQListView *>(self)->take(key, call);
}

//  the method list moc wrote for QListView, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QListView() {
  return &QListView::staticMetaObject;
}

//  QRect QListView::visualRect(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK9QListView10visualRectERK11QModelIndex(
    const QListView *self,
    const QModelIndex *index) {
  return new QRect(self->QListView::visualRect(*index));
}

//  void QListView::scrollTo(const QModelIndex &index, ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView8scrollToERK11QModelIndexN17QAbstractItemView10ScrollHintE(
    QListView *self,
    const QModelIndex *index,
    QAbstractItemView::ScrollHint hint) {
  self->QListView::scrollTo(*index, hint);
}

//  QModelIndex QListView::indexAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK9QListView7indexAtERK6QPoint(
    const QListView *self,
    const QPoint *p) {
  return new QModelIndex(self->QListView::indexAt(*p));
}

//  void QListView::doItemsLayout()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView13doItemsLayoutEv(QListView *self) {
  self->QListView::doItemsLayout();
}

//  void QListView::reset()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView5resetEv(QListView *self) {
  self->QListView::reset();
}

//  void QListView::setRootIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView12setRootIndexERK11QModelIndex(
    QListView *self,
    const QModelIndex *index) {
  self->QListView::setRootIndex(*index);
}

//  bool QListView::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN9QListView5eventEP6QEvent(QListView *self, QEvent *e) {
  return static_cast<OwnQListView *>(self)->OwnQListView::event(e);
}

//  void QListView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView16scrollContentsByEii(
    QListView *self,
    int dx,
    int dy) {
  static_cast<OwnQListView *>(self)->OwnQListView::scrollContentsBy(dx, dy);
}

//  void QListView::rowsInserted(const QModelIndex &parent, int start, int
//      end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView12rowsInsertedERK11QModelIndexii(
    QListView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  static_cast<OwnQListView *>(self)->OwnQListView::rowsInserted(
      *parent,
      start,
      end);
}

//  void QListView::rowsAboutToBeRemoved(const QModelIndex &parent, int
//      start, int end)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView20rowsAboutToBeRemovedERK11QModelIndexii(
    QListView *self,
    const QModelIndex *parent,
    int start,
    int end) {
  static_cast<OwnQListView *>(self)->OwnQListView::rowsAboutToBeRemoved(
      *parent,
      start,
      end);
}

//  void QListView::mouseMoveEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView14mouseMoveEventEP11QMouseEvent(
    QListView *self,
    QMouseEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::mouseMoveEvent(e);
}

//  void QListView::mouseReleaseEvent(QMouseEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView17mouseReleaseEventEP11QMouseEvent(
    QListView *self,
    QMouseEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::mouseReleaseEvent(e);
}

#if QT_CONFIG(wheelevent)
//  void QListView::wheelEvent(QWheelEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView10wheelEventEP11QWheelEvent(
    QListView *self,
    QWheelEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::wheelEvent(e);
}
#endif  // QT_CONFIG(wheelevent)

//  void QListView::timerEvent(QTimerEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView10timerEventEP11QTimerEvent(
    QListView *self,
    QTimerEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::timerEvent(e);
}

//  void QListView::resizeEvent(QResizeEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView11resizeEventEP12QResizeEvent(
    QListView *self,
    QResizeEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::resizeEvent(e);
}

#if QT_CONFIG(draganddrop)
//  void QListView::dragMoveEvent(QDragMoveEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView13dragMoveEventEP14QDragMoveEvent(
    QListView *self,
    QDragMoveEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::dragMoveEvent(e);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QListView::dragLeaveEvent(QDragLeaveEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView14dragLeaveEventEP15QDragLeaveEvent(
    QListView *self,
    QDragLeaveEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::dragLeaveEvent(e);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QListView::dropEvent(QDropEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView9dropEventEP10QDropEvent(
    QListView *self,
    QDropEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::dropEvent(e);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QListView::startDrag(Qt::DropActions supportedActions)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView9startDragE6QFlagsIN2Qt10DropActionEE(
    QListView *self,
    int supportedActions) {
  static_cast<OwnQListView *>(self)->OwnQListView::startDrag(
      QFlags<Qt::DropAction>::fromInt(supportedActions));
}
#endif  // QT_CONFIG(draganddrop)

//  void QListView::initViewItemOption(QStyleOptionViewItem *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK9QListView18initViewItemOptionEP20QStyleOptionViewItem(
    const QListView *self,
    QStyleOptionViewItem *option) {
  static_cast<const OwnQListView *>(self)->OwnQListView::initViewItemOption(
      option);
}

//  void QListView::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView10paintEventEP11QPaintEvent(
    QListView *self,
    QPaintEvent *e) {
  static_cast<OwnQListView *>(self)->OwnQListView::paintEvent(e);
}

//  int QListView::horizontalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK9QListView16horizontalOffsetEv(const QListView *self) {
  return static_cast<const OwnQListView *>(self)->OwnQListView::horizontalOffset();
}

//  int QListView::verticalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK9QListView14verticalOffsetEv(const QListView *self) {
  return static_cast<const OwnQListView *>(self)->OwnQListView::verticalOffset();
}

//  void QListView::setSelection(const QRect &rect,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QListView *self,
    const QRect *rect,
    int command) {
  static_cast<OwnQListView *>(self)->OwnQListView::setSelection(
      *rect,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  QRegion QListView::visualRegionForSelection(const QItemSelection
//      &selection) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_own_ZNK9QListView24visualRegionForSelectionERK14QItemSelection(
    const QListView *self,
    const QItemSelection *selection) {
  return new QRegion(
      static_cast<const OwnQListView *>(self)->OwnQListView::visualRegionForSelection(
          *selection));
}

//  void QListView::updateGeometries()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView16updateGeometriesEv(QListView *self) {
  static_cast<OwnQListView *>(self)->OwnQListView::updateGeometries();
}

//  bool QListView::isIndexHidden(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK9QListView13isIndexHiddenERK11QModelIndex(
    const QListView *self,
    const QModelIndex *index) {
  return static_cast<const OwnQListView *>(self)->OwnQListView::isIndexHidden(
      *index);
}

//  void QListView::selectionChanged(const QItemSelection &selected, const
//      QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView16selectionChangedERK14QItemSelectionS2_(
    QListView *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  static_cast<OwnQListView *>(self)->OwnQListView::selectionChanged(
      *selected,
      *deselected);
}

//  void QListView::currentChanged(const QModelIndex &current, const
//      QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView14currentChangedERK11QModelIndexS2_(
    QListView *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  static_cast<OwnQListView *>(self)->OwnQListView::currentChanged(
      *current,
      *previous);
}

//  QSize QListView::viewportSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK9QListView16viewportSizeHintEv(const QListView *self) {
  return new QSize(
      static_cast<const OwnQListView *>(self)->OwnQListView::viewportSizeHint());
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(listview)
#if QT_CONFIG(listview)

//  QModelIndex QListView::moveCursor(CursorAction cursorAction,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZN9QListView10moveCursorEN17QAbstractItemView12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE(
    QListView *self,
    QAbstractItemView::CursorAction cursorAction,
    int modifiers) {
  return new QModelIndex(
      static_cast<OwnQListView *>(self)->OwnQListView::moveCursor(
          cursorAction,
          QFlags<Qt::KeyboardModifier>::fromInt(modifiers)));
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(listview)
#if QT_CONFIG(listview)

//  void QListView::dataChanged(const QModelIndex &topLeft, const QModelIndex
//      &bottomRight, const QList<int> &roles)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN9QListView11dataChangedERK11QModelIndexS2_RK5QListIiE(
    QListView *self,
    const QModelIndex *topLeft,
    const QModelIndex *bottomRight,
    const QList<int> *roles) {
  static_cast<OwnQListView *>(self)->OwnQListView::dataChanged(
      *topLeft,
      *bottomRight,
      *roles);
}

//  QModelIndexList QListView::selectedIndexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_own_ZNK9QListView15selectedIndexesEv(
    const QListView *self) {
  return new QList<QModelIndex>(
      static_cast<const OwnQListView *>(self)->OwnQListView::selectedIndexes());
}

#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(listview)
