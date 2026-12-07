//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtableview.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tableview)
#if QT_CONFIG(tableview)
#include <QtWidgets/qtableview.h>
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
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QTableView may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQTableView : QTableView {
  using QTableView::scrollContentsBy;
  using QTableView::initViewItemOption;
  using QTableView::paintEvent;
  using QTableView::timerEvent;
  using QTableView::dropEvent;
  using QTableView::horizontalOffset;
  using QTableView::verticalOffset;
  using QTableView::moveCursor;
  using QTableView::setSelection;
  using QTableView::visualRegionForSelection;
  using QTableView::selectedIndexes;
  using QTableView::updateGeometries;
  using QTableView::viewportSizeHint;
  using QTableView::sizeHintForRow;
  using QTableView::sizeHintForColumn;
  using QTableView::verticalScrollbarAction;
  using QTableView::horizontalScrollbarAction;
  using QTableView::isIndexHidden;
  using QTableView::selectionChanged;
  using QTableView::currentChanged;
};

//  A QTableView that Python can take functions over in. Every QTableView
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall0)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall1)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall2)(const void *, QItemSelectionModel *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall3)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QRect * (*CuteQTableViewCall4)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall5)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QModelIndex * (*CuteQTableViewCall6)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall7)(const void *, int, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall8)(const void *, QStyleOptionViewItem *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall9)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(tableview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall10)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall11)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableViewCall12)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableViewCall13)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QModelIndex * (*CuteQTableViewCall14)(const void *, int, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall15)(const void *, const QRect *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QRegion * (*CuteQTableViewCall16)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QList<QModelIndex> * (*CuteQTableViewCall17)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall18)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
typedef const QSize * (*CuteQTableViewCall19)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableViewCall20)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableViewCall21)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall22)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall23)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef bool (*CuteQTableViewCall24)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall25)(const void *, const QItemSelection *, const QItemSelection *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableViewCall26)(const void *, const QModelIndex *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall27)(const void *, const QString *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void * (*CuteQTableViewCall28)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef const QVariant * (*CuteQTableViewCall29)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall30)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall31)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall32)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall33)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall34)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall35)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall36)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall37)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall38)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall39)(const void *, QWidget *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall40)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall41)(const void *, QObject *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableViewCall42)(const void *, const QModelIndex *, int, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQTableViewCall43)(const void *, const QModelIndex *, const QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQTableViewCall44)(const void *, int, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableViewCall45)(const void *, bool, int *);
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableViewCall46)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableViewCall47)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall48)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall49)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall50)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall51)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall52)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall53)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall54)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall55)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall56)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall57)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall58)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableViewCall59)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableViewCall60)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQTableViewCall61)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQTableViewCall62)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTableViewCall63)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTableViewCall64)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTableViewCall65)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQTableViewCall66)(const void *, QEvent *, int *);
typedef void (*CuteQTableViewCall67)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQTableViewCall68)(const void *, int *);
typedef void (*CuteQTableViewCall69)(const void *, bool, int *);
typedef int (*CuteQTableViewCall70)(const void *, int, int *);
typedef bool (*CuteQTableViewCall71)(const void *, int *);
typedef void * (*CuteQTableViewCall72)(const void *, int *);
typedef void (*CuteQTableViewCall73)(const void *, QKeyEvent *, int *);
typedef void (*CuteQTableViewCall74)(const void *, QEnterEvent *, int *);
typedef void (*CuteQTableViewCall75)(const void *, QEvent *, int *);
typedef void (*CuteQTableViewCall76)(const void *, QMoveEvent *, int *);
typedef void (*CuteQTableViewCall77)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQTableViewCall78)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQTableViewCall79)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
typedef void (*CuteQTableViewCall80)(const void *, QShowEvent *, int *);
typedef void (*CuteQTableViewCall81)(const void *, QHideEvent *, int *);
typedef bool (*CuteQTableViewCall82)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQTableViewCall83)(const void *, int, int *);
typedef void (*CuteQTableViewCall84)(const void *, QPainter *, int *);
typedef void * (*CuteQTableViewCall85)(const void *, QPoint *, int *);
typedef void * (*CuteQTableViewCall86)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableViewCall87)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableViewCall88)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableViewCall89)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableViewCall90)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTableView : public QTableView {
public:
  using QTableView::QTableView;
  void *taken[91] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8setModelEP18QAbstractItemModel")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setRootIndexERK11QModelIndex")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView17setSelectionModelEP19QItemSelectionModel")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView13doItemsLayoutEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView10visualRectERK11QModelIndex")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8scrollToERK11QModelIndexNS_10ScrollHintE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView7indexAtERK6QPoint")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea16scrollContentsByEii")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView18initViewItemOptionEP20QStyleOptionViewItem")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16horizontalOffsetEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14verticalOffsetEv")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10moveCursorENS_12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView24visualRegionForSelectionERK14QItemSelection")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView15selectedIndexesEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateGeometriesEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK19QAbstractScrollArea16viewportSizeHintEv")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14sizeHintForRowEi")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView17sizeHintForColumnEi")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView23verticalScrollbarActionEi")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView25horizontalScrollbarActionEi")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView13isIndexHiddenERK11QModelIndex")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16selectionChangedERK14QItemSelectionS2_")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14currentChangedERK11QModelIndexS2_")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14keyboardSearchERK7QString")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView20itemDelegateForIndexERK11QModelIndex")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView5resetEv")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9selectAllEv")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11dataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12rowsInsertedERK11QModelIndexii")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView20rowsAboutToBeRemovedERK11QModelIndexii")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateEditorDataEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView22updateEditorGeometriesEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView29verticalScrollbarValueChangedEi")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView31horizontalScrollbarValueChangedEi")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11closeEditorEP7QWidgetN21QAbstractItemDelegate11EndEditHintE")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10commitDataEP7QWidget")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView15editorDestroyedEP7QObject")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView4editERK11QModelIndexNS_11EditTriggerEP6QEvent")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16selectionCommandERK11QModelIndexPK6QEvent")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9startDragE6QFlagsIN2Qt10DropActionEE")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13viewportEventEP6QEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[60] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[61] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[62] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13setupViewportEP7QWidget")) {
      taken[63] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[64] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(wheelevent)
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
#if QT_CONFIG(tableview)
  //  void QTableView::setModel(QAbstractItemModel *model)
  void setModel(QAbstractItemModel *model) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTableViewCall0 cuteCall = reinterpret_cast<CuteQTableViewCall0>(taken[0]);
      cuteCall(this, model, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::setModel(model);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::setRootIndex(const QModelIndex &index)
  void setRootIndex(const QModelIndex &index) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTableViewCall1 cuteCall = reinterpret_cast<CuteQTableViewCall1>(taken[1]);
      cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::setRootIndex(index);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::setSelectionModel(QItemSelectionModel
  //      *selectionModel)
  void setSelectionModel(QItemSelectionModel *selectionModel) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTableViewCall2 cuteCall = reinterpret_cast<CuteQTableViewCall2>(taken[2]);
      cuteCall(this, selectionModel, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::setSelectionModel(selectionModel);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::doItemsLayout()
  void doItemsLayout() override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTableViewCall3 cuteCall = reinterpret_cast<CuteQTableViewCall3>(taken[3]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::doItemsLayout();
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  QRect QTableView::visualRect(const QModelIndex &index) const
  QRect visualRect(const QModelIndex &index) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTableViewCall4 cuteCall = reinterpret_cast<CuteQTableViewCall4>(taken[4]);
      const QRect * cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableView::visualRect(index);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::scrollTo(const QModelIndex &index, ScrollHint hint)
  void scrollTo(
      const QModelIndex &index,
      QAbstractItemView::ScrollHint hint) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTableViewCall5 cuteCall = reinterpret_cast<CuteQTableViewCall5>(taken[5]);
      cuteCall(this, &index, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::scrollTo(index, hint);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  QModelIndex QTableView::indexAt(const QPoint &p) const
  QModelIndex indexAt(const QPoint &p) const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTableViewCall6 cuteCall = reinterpret_cast<CuteQTableViewCall6>(taken[6]);
      const QModelIndex * cuteGiven = cuteCall(this, &p, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableView::indexAt(p);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
  //  void QTableView::scrollContentsBy(int dx, int dy)
  void scrollContentsBy(int dx, int dy) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTableViewCall7 cuteCall = reinterpret_cast<CuteQTableViewCall7>(taken[7]);
      cuteCall(this, dx, dy, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::scrollContentsBy(dx, dy);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::initViewItemOption(QStyleOptionViewItem *option)
  //      const
  void initViewItemOption(QStyleOptionViewItem *option) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTableViewCall8 cuteCall = reinterpret_cast<CuteQTableViewCall8>(taken[8]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::initViewItemOption(option);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(tableview)
  //  void QTableView::paintEvent(QPaintEvent *e)
  void paintEvent(QPaintEvent *e) override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTableViewCall9 cuteCall = reinterpret_cast<CuteQTableViewCall9>(taken[9]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::paintEvent(e);
  }
#endif  // QT_CONFIG(tableview)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tableview)
  //  void QTableView::timerEvent(QTimerEvent *event)
  void timerEvent(QTimerEvent *event) override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTableViewCall10 cuteCall = reinterpret_cast<CuteQTableViewCall10>(taken[10]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::timerEvent(event);
  }
#endif  // QT_CONFIG(tableview)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(tableview)
  //  void QTableView::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTableViewCall11 cuteCall = reinterpret_cast<CuteQTableViewCall11>(taken[11]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::dropEvent(event);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  int QTableView::horizontalOffset() const
  int horizontalOffset() const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTableViewCall12 cuteCall = reinterpret_cast<CuteQTableViewCall12>(taken[12]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTableView::horizontalOffset();
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  int QTableView::verticalOffset() const
  int verticalOffset() const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTableViewCall13 cuteCall = reinterpret_cast<CuteQTableViewCall13>(taken[13]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTableView::verticalOffset();
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  QModelIndex QTableView::moveCursor(CursorAction cursorAction,
  //      Qt::KeyboardModifiers modifiers)
  QModelIndex moveCursor(
      QAbstractItemView::CursorAction cursorAction,
      Qt::KeyboardModifiers modifiers) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTableViewCall14 cuteCall = reinterpret_cast<CuteQTableViewCall14>(taken[14]);
      const QModelIndex * cuteGiven = cuteCall(this, static_cast<int>(cursorAction), static_cast<int>(modifiers.toInt()), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableView::moveCursor(cursorAction, modifiers);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::setSelection(const QRect &rect,
  //      QItemSelectionModel::SelectionFlags command)
  void setSelection(
      const QRect &rect,
      QItemSelectionModel::SelectionFlags command) override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTableViewCall15 cuteCall = reinterpret_cast<CuteQTableViewCall15>(taken[15]);
      cuteCall(this, &rect, static_cast<int>(command.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::setSelection(rect, command);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  QRegion QTableView::visualRegionForSelection(const QItemSelection
  //      &selection) const
  QRegion visualRegionForSelection(
      const QItemSelection &selection) const override {
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTableViewCall16 cuteCall = reinterpret_cast<CuteQTableViewCall16>(taken[16]);
      const QRegion * cuteGiven = cuteCall(this, &selection, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableView::visualRegionForSelection(selection);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  QModelIndexList QTableView::selectedIndexes() const
  QModelIndexList selectedIndexes() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTableViewCall17 cuteCall = reinterpret_cast<CuteQTableViewCall17>(taken[17]);
      const QList<QModelIndex> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableView::selectedIndexes();
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::updateGeometries()
  void updateGeometries() override {
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTableViewCall18 cuteCall = reinterpret_cast<CuteQTableViewCall18>(taken[18]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::updateGeometries();
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
  //  QSize QTableView::viewportSizeHint() const
  QSize viewportSizeHint() const override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTableViewCall19 cuteCall = reinterpret_cast<CuteQTableViewCall19>(taken[19]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableView::viewportSizeHint();
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  int QTableView::sizeHintForRow(int row) const
  int sizeHintForRow(int row) const override {
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTableViewCall20 cuteCall = reinterpret_cast<CuteQTableViewCall20>(taken[20]);
      int cuteGiven = cuteCall(this, row, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTableView::sizeHintForRow(row);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  int QTableView::sizeHintForColumn(int column) const
  int sizeHintForColumn(int column) const override {
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTableViewCall21 cuteCall = reinterpret_cast<CuteQTableViewCall21>(taken[21]);
      int cuteGiven = cuteCall(this, column, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTableView::sizeHintForColumn(column);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::verticalScrollbarAction(int action)
  void verticalScrollbarAction(int action) override {
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTableViewCall22 cuteCall = reinterpret_cast<CuteQTableViewCall22>(taken[22]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::verticalScrollbarAction(action);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::horizontalScrollbarAction(int action)
  void horizontalScrollbarAction(int action) override {
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTableViewCall23 cuteCall = reinterpret_cast<CuteQTableViewCall23>(taken[23]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::horizontalScrollbarAction(action);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  bool QTableView::isIndexHidden(const QModelIndex &index) const
  bool isIndexHidden(const QModelIndex &index) const override {
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTableViewCall24 cuteCall = reinterpret_cast<CuteQTableViewCall24>(taken[24]);
      bool cuteGiven = cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTableView::isIndexHidden(index);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::selectionChanged(const QItemSelection &selected,
  //      const QItemSelection &deselected)
  void selectionChanged(
      const QItemSelection &selected,
      const QItemSelection &deselected) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTableViewCall25 cuteCall = reinterpret_cast<CuteQTableViewCall25>(taken[25]);
      cuteCall(this, &selected, &deselected, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::selectionChanged(selected, deselected);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::currentChanged(const QModelIndex &current, const
  //      QModelIndex &previous)
  void currentChanged(
      const QModelIndex &current,
      const QModelIndex &previous) override {
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTableViewCall26 cuteCall = reinterpret_cast<CuteQTableViewCall26>(taken[26]);
      cuteCall(this, &current, &previous, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::currentChanged(current, previous);
  }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::keyboardSearch(const QString &search)
  void keyboardSearch(const QString &search) override {
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTableViewCall27 cuteCall = reinterpret_cast<CuteQTableViewCall27>(taken[27]);
      cuteCall(this, &search, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::keyboardSearch(search);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  QAbstractItemDelegate *QAbstractItemView::itemDelegateForIndex(const
  //      QModelIndex &index) const
  QAbstractItemDelegate *itemDelegateForIndex(
      const QModelIndex &index) const override {
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQTableViewCall28 cuteCall = reinterpret_cast<CuteQTableViewCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQTableViewCall29 cuteCall = reinterpret_cast<CuteQTableViewCall29>(taken[29]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemView::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::reset()
  void reset() override {
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQTableViewCall30 cuteCall = reinterpret_cast<CuteQTableViewCall30>(taken[30]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::reset();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::selectAll()
  void selectAll() override {
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQTableViewCall31 cuteCall = reinterpret_cast<CuteQTableViewCall31>(taken[31]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::selectAll();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::dataChanged(const QModelIndex &topLeft, const
  //      QModelIndex &bottomRight, const QList<int> &roles)
  void dataChanged(
      const QModelIndex &topLeft,
      const QModelIndex &bottomRight,
      const QList<int> &roles) override {
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQTableViewCall32 cuteCall = reinterpret_cast<CuteQTableViewCall32>(taken[32]);
      cuteCall(this, &topLeft, &bottomRight, &roles, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dataChanged(topLeft, bottomRight, roles);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::rowsInserted(const QModelIndex &parent, int
  //      start, int end)
  void rowsInserted(const QModelIndex &parent, int start, int end) override {
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQTableViewCall33 cuteCall = reinterpret_cast<CuteQTableViewCall33>(taken[33]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::rowsInserted(parent, start, end);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::rowsAboutToBeRemoved(const QModelIndex
  //      &parent, int start, int end)
  void rowsAboutToBeRemoved(
      const QModelIndex &parent,
      int start,
      int end) override {
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQTableViewCall34 cuteCall = reinterpret_cast<CuteQTableViewCall34>(taken[34]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::rowsAboutToBeRemoved(parent, start, end);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorData()
  void updateEditorData() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQTableViewCall35 cuteCall = reinterpret_cast<CuteQTableViewCall35>(taken[35]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorData();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorGeometries()
  void updateEditorGeometries() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQTableViewCall36 cuteCall = reinterpret_cast<CuteQTableViewCall36>(taken[36]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorGeometries();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::verticalScrollbarValueChanged(int value)
  void verticalScrollbarValueChanged(int value) override {
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQTableViewCall37 cuteCall = reinterpret_cast<CuteQTableViewCall37>(taken[37]);
      cuteCall(this, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::verticalScrollbarValueChanged(value);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::horizontalScrollbarValueChanged(int value)
  void horizontalScrollbarValueChanged(int value) override {
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQTableViewCall38 cuteCall = reinterpret_cast<CuteQTableViewCall38>(taken[38]);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQTableViewCall39 cuteCall = reinterpret_cast<CuteQTableViewCall39>(taken[39]);
      cuteCall(this, editor, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::closeEditor(editor, hint);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::commitData(QWidget *editor)
  void commitData(QWidget *editor) override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQTableViewCall40 cuteCall = reinterpret_cast<CuteQTableViewCall40>(taken[40]);
      cuteCall(this, editor, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::commitData(editor);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::editorDestroyed(QObject *editor)
  void editorDestroyed(QObject *editor) override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQTableViewCall41 cuteCall = reinterpret_cast<CuteQTableViewCall41>(taken[41]);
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
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQTableViewCall42 cuteCall = reinterpret_cast<CuteQTableViewCall42>(taken[42]);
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
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQTableViewCall43 cuteCall = reinterpret_cast<CuteQTableViewCall43>(taken[43]);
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
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQTableViewCall44 cuteCall = reinterpret_cast<CuteQTableViewCall44>(taken[44]);
      cuteCall(this, static_cast<int>(supportedActions.toInt()), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::startDrag(supportedActions);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQTableViewCall45 cuteCall = reinterpret_cast<CuteQTableViewCall45>(taken[45]);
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
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQTableViewCall46 cuteCall = reinterpret_cast<CuteQTableViewCall46>(taken[46]);
      bool cuteGiven = cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::event(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::viewportEvent(QEvent *event)
  bool viewportEvent(QEvent *event) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQTableViewCall47 cuteCall = reinterpret_cast<CuteQTableViewCall47>(taken[47]);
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
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQTableViewCall48 cuteCall = reinterpret_cast<CuteQTableViewCall48>(taken[48]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mousePressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQTableViewCall49 cuteCall = reinterpret_cast<CuteQTableViewCall49>(taken[49]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQTableViewCall50 cuteCall = reinterpret_cast<CuteQTableViewCall50>(taken[50]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQTableViewCall51 cuteCall = reinterpret_cast<CuteQTableViewCall51>(taken[51]);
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
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQTableViewCall52 cuteCall = reinterpret_cast<CuteQTableViewCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dragEnterEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::dragMoveEvent(QDragMoveEvent *event)
  void dragMoveEvent(QDragMoveEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQTableViewCall53 cuteCall = reinterpret_cast<CuteQTableViewCall53>(taken[53]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dragMoveEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::dragLeaveEvent(QDragLeaveEvent *event)
  void dragLeaveEvent(QDragLeaveEvent *event) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQTableViewCall54 cuteCall = reinterpret_cast<CuteQTableViewCall54>(taken[54]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::dragLeaveEvent(event);
  }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::focusInEvent(QFocusEvent *event)
  void focusInEvent(QFocusEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQTableViewCall55 cuteCall = reinterpret_cast<CuteQTableViewCall55>(taken[55]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusInEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQTableViewCall56 cuteCall = reinterpret_cast<CuteQTableViewCall56>(taken[56]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusOutEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQTableViewCall57 cuteCall = reinterpret_cast<CuteQTableViewCall57>(taken[57]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::keyPressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQTableViewCall58 cuteCall = reinterpret_cast<CuteQTableViewCall58>(taken[58]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::resizeEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQTableViewCall59 cuteCall = reinterpret_cast<CuteQTableViewCall59>(taken[59]);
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
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQTableViewCall60 cuteCall = reinterpret_cast<CuteQTableViewCall60>(taken[60]);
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
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQTableViewCall61 cuteCall = reinterpret_cast<CuteQTableViewCall61>(taken[61]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::minimumSizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::sizeHint() const
  QSize sizeHint() const override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQTableViewCall62 cuteCall = reinterpret_cast<CuteQTableViewCall62>(taken[62]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::sizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::setupViewport(QWidget *viewport)
  void setupViewport(QWidget *viewport) override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteQTableViewCall63 cuteCall = reinterpret_cast<CuteQTableViewCall63>(taken[63]);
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
    if (taken[64]) {
      int cuteHandled = 0;
      CuteQTableViewCall64 cuteCall = reinterpret_cast<CuteQTableViewCall64>(taken[64]);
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
    if (taken[65]) {
      int cuteHandled = 0;
      CuteQTableViewCall65 cuteCall = reinterpret_cast<CuteQTableViewCall65>(taken[65]);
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
      CuteQTableViewCall66 cuteCall = reinterpret_cast<CuteQTableViewCall66>(taken[66]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::changeEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[67]) {
      int cuteHandled = 0;
      CuteQTableViewCall67 cuteCall = reinterpret_cast<CuteQTableViewCall67>(taken[67]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[68]) {
      int cuteHandled = 0;
      CuteQTableViewCall68 cuteCall = reinterpret_cast<CuteQTableViewCall68>(taken[68]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[69]) {
      int cuteHandled = 0;
      CuteQTableViewCall69 cuteCall = reinterpret_cast<CuteQTableViewCall69>(taken[69]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[70]) {
      int cuteHandled = 0;
      CuteQTableViewCall70 cuteCall = reinterpret_cast<CuteQTableViewCall70>(taken[70]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[71]) {
      int cuteHandled = 0;
      CuteQTableViewCall71 cuteCall = reinterpret_cast<CuteQTableViewCall71>(taken[71]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[72]) {
      int cuteHandled = 0;
      CuteQTableViewCall72 cuteCall = reinterpret_cast<CuteQTableViewCall72>(taken[72]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[73]) {
      int cuteHandled = 0;
      CuteQTableViewCall73 cuteCall = reinterpret_cast<CuteQTableViewCall73>(taken[73]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[74]) {
      int cuteHandled = 0;
      CuteQTableViewCall74 cuteCall = reinterpret_cast<CuteQTableViewCall74>(taken[74]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[75]) {
      int cuteHandled = 0;
      CuteQTableViewCall75 cuteCall = reinterpret_cast<CuteQTableViewCall75>(taken[75]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[76]) {
      int cuteHandled = 0;
      CuteQTableViewCall76 cuteCall = reinterpret_cast<CuteQTableViewCall76>(taken[76]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[77]) {
      int cuteHandled = 0;
      CuteQTableViewCall77 cuteCall = reinterpret_cast<CuteQTableViewCall77>(taken[77]);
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
      CuteQTableViewCall78 cuteCall = reinterpret_cast<CuteQTableViewCall78>(taken[78]);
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
      CuteQTableViewCall79 cuteCall = reinterpret_cast<CuteQTableViewCall79>(taken[79]);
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
      CuteQTableViewCall80 cuteCall = reinterpret_cast<CuteQTableViewCall80>(taken[80]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[81]) {
      int cuteHandled = 0;
      CuteQTableViewCall81 cuteCall = reinterpret_cast<CuteQTableViewCall81>(taken[81]);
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
      CuteQTableViewCall82 cuteCall = reinterpret_cast<CuteQTableViewCall82>(taken[82]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[83]) {
      int cuteHandled = 0;
      CuteQTableViewCall83 cuteCall = reinterpret_cast<CuteQTableViewCall83>(taken[83]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[84]) {
      int cuteHandled = 0;
      CuteQTableViewCall84 cuteCall = reinterpret_cast<CuteQTableViewCall84>(taken[84]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[85]) {
      int cuteHandled = 0;
      CuteQTableViewCall85 cuteCall = reinterpret_cast<CuteQTableViewCall85>(taken[85]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[86]) {
      int cuteHandled = 0;
      CuteQTableViewCall86 cuteCall = reinterpret_cast<CuteQTableViewCall86>(taken[86]);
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
      CuteQTableViewCall87 cuteCall = reinterpret_cast<CuteQTableViewCall87>(taken[87]);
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
      CuteQTableViewCall88 cuteCall = reinterpret_cast<CuteQTableViewCall88>(taken[88]);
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
      CuteQTableViewCall89 cuteCall = reinterpret_cast<CuteQTableViewCall89>(taken[89]);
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
      CuteQTableViewCall90 cuteCall = reinterpret_cast<CuteQTableViewCall90>(taken[90]);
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
    return cuteClassMeta ? cuteClassMeta : QTableView::metaObject();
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
    return QTableView::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTableView::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK10QTableView10metaObjectEv(
    const QTableView *self) {
  return self->metaObject();
}

//  void *QTableView::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN10QTableView11qt_metacastEPKc(
    QTableView *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTableView::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN10QTableView11qt_metacallEN11QMetaObject4CallEiPPv(
    QTableView *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTableView::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN10QTableView2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTableView::tr(s, c, n));
}

//  QTableView::QTableView(QWidget *parent)
extern "C" Q_DECL_EXPORT
QTableView *ritual_ZN10QTableViewC1EP7QWidget(QWidget *parent) {
  return new CuteQTableView(parent);
}

//  QTableView::~QTableView()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableViewD1Ev(QTableView *self) {
  delete self;
}

//  void QTableView::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView8setModelEP18QAbstractItemModel(
    QTableView *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  void QTableView::setRootIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView12setRootIndexERK11QModelIndex(
    QTableView *self,
    const QModelIndex *index) {
  self->setRootIndex(*index);
}

//  void QTableView::setSelectionModel(QItemSelectionModel *selectionModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView17setSelectionModelEP19QItemSelectionModel(
    QTableView *self,
    QItemSelectionModel *selectionModel) {
  self->setSelectionModel(selectionModel);
}

//  void QTableView::doItemsLayout()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView13doItemsLayoutEv(QTableView *self) {
  self->doItemsLayout();
}

//  QHeaderView *QTableView::horizontalHeader() const
extern "C" Q_DECL_EXPORT
QHeaderView *ritual_ZNK10QTableView16horizontalHeaderEv(
    const QTableView *self) {
  return self->horizontalHeader();
}

//  QHeaderView *QTableView::verticalHeader() const
extern "C" Q_DECL_EXPORT
QHeaderView *ritual_ZNK10QTableView14verticalHeaderEv(
    const QTableView *self) {
  return self->verticalHeader();
}

//  void QTableView::setHorizontalHeader(QHeaderView *header)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView19setHorizontalHeaderEP11QHeaderView(
    QTableView *self,
    QHeaderView *header) {
  self->setHorizontalHeader(header);
}

//  void QTableView::setVerticalHeader(QHeaderView *header)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView17setVerticalHeaderEP11QHeaderView(
    QTableView *self,
    QHeaderView *header) {
  self->setVerticalHeader(header);
}

//  int QTableView::rowViewportPosition(int row) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView19rowViewportPositionEi(
    const QTableView *self,
    int row) {
  return self->rowViewportPosition(row);
}

//  int QTableView::rowAt(int y) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView5rowAtEi(const QTableView *self, int y) {
  return self->rowAt(y);
}

//  void QTableView::setRowHeight(int row, int height)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView12setRowHeightEii(
    QTableView *self,
    int row,
    int height) {
  self->setRowHeight(row, height);
}

//  int QTableView::rowHeight(int row) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView9rowHeightEi(const QTableView *self, int row) {
  return self->rowHeight(row);
}

//  int QTableView::columnViewportPosition(int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView22columnViewportPositionEi(
    const QTableView *self,
    int column) {
  return self->columnViewportPosition(column);
}

//  int QTableView::columnAt(int x) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView8columnAtEi(const QTableView *self, int x) {
  return self->columnAt(x);
}

//  void QTableView::setColumnWidth(int column, int width)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView14setColumnWidthEii(
    QTableView *self,
    int column,
    int width) {
  self->setColumnWidth(column, width);
}

//  int QTableView::columnWidth(int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView11columnWidthEi(
    const QTableView *self,
    int column) {
  return self->columnWidth(column);
}

//  bool QTableView::isRowHidden(int row) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTableView11isRowHiddenEi(const QTableView *self, int row) {
  return self->isRowHidden(row);
}

//  void QTableView::setRowHidden(int row, bool hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView12setRowHiddenEib(
    QTableView *self,
    int row,
    bool hide) {
  self->setRowHidden(row, hide);
}

//  bool QTableView::isColumnHidden(int column) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTableView14isColumnHiddenEi(
    const QTableView *self,
    int column) {
  return self->isColumnHidden(column);
}

//  void QTableView::setColumnHidden(int column, bool hide)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView15setColumnHiddenEib(
    QTableView *self,
    int column,
    bool hide) {
  self->setColumnHidden(column, hide);
}

//  void QTableView::setSortingEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView17setSortingEnabledEb(
    QTableView *self,
    bool enable) {
  self->setSortingEnabled(enable);
}

//  bool QTableView::isSortingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTableView16isSortingEnabledEv(const QTableView *self) {
  return self->isSortingEnabled();
}

//  bool QTableView::showGrid() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTableView8showGridEv(const QTableView *self) {
  return self->showGrid();
}

//  Qt::PenStyle QTableView::gridStyle() const
extern "C" Q_DECL_EXPORT
Qt::PenStyle ritual_ZNK10QTableView9gridStyleEv(const QTableView *self) {
  return self->gridStyle();
}

//  void QTableView::setGridStyle(Qt::PenStyle style)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView12setGridStyleEN2Qt8PenStyleE(
    QTableView *self,
    Qt::PenStyle style) {
  self->setGridStyle(style);
}

//  void QTableView::setWordWrap(bool on)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView11setWordWrapEb(QTableView *self, bool on) {
  self->setWordWrap(on);
}

//  bool QTableView::wordWrap() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTableView8wordWrapEv(const QTableView *self) {
  return self->wordWrap();
}

#if QT_CONFIG(abstractbutton)
//  void QTableView::setCornerButtonEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView22setCornerButtonEnabledEb(
    QTableView *self,
    bool enable) {
  self->setCornerButtonEnabled(enable);
}
#endif  // QT_CONFIG(abstractbutton)

#if QT_CONFIG(abstractbutton)
//  bool QTableView::isCornerButtonEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTableView21isCornerButtonEnabledEv(
    const QTableView *self) {
  return self->isCornerButtonEnabled();
}
#endif  // QT_CONFIG(abstractbutton)

//  QRect QTableView::visualRect(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK10QTableView10visualRectERK11QModelIndex(
    const QTableView *self,
    const QModelIndex *index) {
  return new QRect(self->visualRect(*index));
}

//  void QTableView::scrollTo(const QModelIndex &index, ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView8scrollToERK11QModelIndexN17QAbstractItemView10ScrollHintE(
    QTableView *self,
    const QModelIndex *index,
    QAbstractItemView::ScrollHint hint) {
  self->scrollTo(*index, hint);
}

//  QModelIndex QTableView::indexAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK10QTableView7indexAtERK6QPoint(
    const QTableView *self,
    const QPoint *p) {
  return new QModelIndex(self->indexAt(*p));
}

//  void QTableView::setSpan(int row, int column, int rowSpan, int
//      columnSpan)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView7setSpanEiiii(
    QTableView *self,
    int row,
    int column,
    int rowSpan,
    int columnSpan) {
  self->setSpan(row, column, rowSpan, columnSpan);
}

//  int QTableView::rowSpan(int row, int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView7rowSpanEii(
    const QTableView *self,
    int row,
    int column) {
  return self->rowSpan(row, column);
}

//  int QTableView::columnSpan(int row, int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView10columnSpanEii(
    const QTableView *self,
    int row,
    int column) {
  return self->columnSpan(row, column);
}

//  void QTableView::clearSpans()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView10clearSpansEv(QTableView *self) {
  self->clearSpans();
}

//  void QTableView::selectRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView9selectRowEi(QTableView *self, int row) {
  self->selectRow(row);
}

//  void QTableView::selectColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView12selectColumnEi(QTableView *self, int column) {
  self->selectColumn(column);
}

//  void QTableView::hideRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView7hideRowEi(QTableView *self, int row) {
  self->hideRow(row);
}

//  void QTableView::hideColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView10hideColumnEi(QTableView *self, int column) {
  self->hideColumn(column);
}

//  void QTableView::showRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView7showRowEi(QTableView *self, int row) {
  self->showRow(row);
}

//  void QTableView::showColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView10showColumnEi(QTableView *self, int column) {
  self->showColumn(column);
}

//  void QTableView::resizeRowToContents(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView19resizeRowToContentsEi(
    QTableView *self,
    int row) {
  self->resizeRowToContents(row);
}

//  void QTableView::resizeRowsToContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView20resizeRowsToContentsEv(QTableView *self) {
  self->resizeRowsToContents();
}

//  void QTableView::resizeColumnToContents(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView22resizeColumnToContentsEi(
    QTableView *self,
    int column) {
  self->resizeColumnToContents(column);
}

//  void QTableView::resizeColumnsToContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView23resizeColumnsToContentsEv(QTableView *self) {
  self->resizeColumnsToContents();
}

//  void QTableView::sortByColumn(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView12sortByColumnEiN2Qt9SortOrderE(
    QTableView *self,
    int column,
    Qt::SortOrder order) {
  self->sortByColumn(column, order);
}

//  void QTableView::setShowGrid(bool show)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView11setShowGridEb(QTableView *self, bool show) {
  self->setShowGrid(show);
}

//  void QTableView::rowMoved(int row, int oldIndex, int newIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView8rowMovedEiii(
    QTableView *self,
    int row,
    int oldIndex,
    int newIndex) {
  self->rowMoved(row, oldIndex, newIndex);
}

//  void QTableView::columnMoved(int column, int oldIndex, int newIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView11columnMovedEiii(
    QTableView *self,
    int column,
    int oldIndex,
    int newIndex) {
  self->columnMoved(column, oldIndex, newIndex);
}

//  void QTableView::rowResized(int row, int oldHeight, int newHeight)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView10rowResizedEiii(
    QTableView *self,
    int row,
    int oldHeight,
    int newHeight) {
  self->rowResized(row, oldHeight, newHeight);
}

//  void QTableView::columnResized(int column, int oldWidth, int newWidth)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView13columnResizedEiii(
    QTableView *self,
    int column,
    int oldWidth,
    int newWidth) {
  self->columnResized(column, oldWidth, newWidth);
}

//  void QTableView::rowCountChanged(int oldCount, int newCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView15rowCountChangedEii(
    QTableView *self,
    int oldCount,
    int newCount) {
  self->rowCountChanged(oldCount, newCount);
}

//  void QTableView::columnCountChanged(int oldCount, int newCount)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView18columnCountChangedEii(
    QTableView *self,
    int oldCount,
    int newCount) {
  self->columnCountChanged(oldCount, newCount);
}

//  QTableView::QTableView(QTableViewPrivate &a0, QWidget *parent)
extern "C" Q_DECL_EXPORT
QTableView *ritual_ZN10QTableViewC1ER17QTableViewPrivateP7QWidget(
    QTableViewPrivate *a0,
    QWidget *parent) {
  return new CuteQTableView(*a0, parent);
}

//  void QTableView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView16scrollContentsByEii(
    QTableView *self,
    int dx,
    int dy) {
  self->scrollContentsBy(dx, dy);
}

//  void QTableView::initViewItemOption(QStyleOptionViewItem *option) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK10QTableView18initViewItemOptionEP20QStyleOptionViewItem(
    const QTableView *self,
    QStyleOptionViewItem *option) {
  self->initViewItemOption(option);
}

//  void QTableView::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView10paintEventEP11QPaintEvent(
    QTableView *self,
    QPaintEvent *e) {
  self->paintEvent(e);
}

//  void QTableView::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView10timerEventEP11QTimerEvent(
    QTableView *self,
    QTimerEvent *event) {
  self->timerEvent(event);
}

#if QT_CONFIG(draganddrop)
//  void QTableView::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView9dropEventEP10QDropEvent(
    QTableView *self,
    QDropEvent *event) {
  self->dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  int QTableView::horizontalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView16horizontalOffsetEv(const QTableView *self) {
  return self->horizontalOffset();
}

//  int QTableView::verticalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView14verticalOffsetEv(const QTableView *self) {
  return self->verticalOffset();
}

//  QModelIndex QTableView::moveCursor(CursorAction cursorAction,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZN10QTableView10moveCursorEN17QAbstractItemView12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE(
    QTableView *self,
    QAbstractItemView::CursorAction cursorAction,
    int modifiers) {
  return new QModelIndex(
      self->moveCursor(
          cursorAction,
          QFlags<Qt::KeyboardModifier>::fromInt(modifiers)));
}

//  void QTableView::setSelection(const QRect &rect,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QTableView *self,
    const QRect *rect,
    int command) {
  self->setSelection(
      *rect,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  QRegion QTableView::visualRegionForSelection(const QItemSelection
//      &selection) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_ZNK10QTableView24visualRegionForSelectionERK14QItemSelection(
    const QTableView *self,
    const QItemSelection *selection) {
  return new QRegion(self->visualRegionForSelection(*selection));
}

//  QModelIndexList QTableView::selectedIndexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_ZNK10QTableView15selectedIndexesEv(
    const QTableView *self) {
  return new QList<QModelIndex>(self->selectedIndexes());
}

//  void QTableView::updateGeometries()
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView16updateGeometriesEv(QTableView *self) {
  self->updateGeometries();
}

//  QSize QTableView::viewportSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_ZNK10QTableView16viewportSizeHintEv(const QTableView *self) {
  return new QSize(self->viewportSizeHint());
}

//  int QTableView::sizeHintForRow(int row) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView14sizeHintForRowEi(
    const QTableView *self,
    int row) {
  return self->sizeHintForRow(row);
}

//  int QTableView::sizeHintForColumn(int column) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView17sizeHintForColumnEi(
    const QTableView *self,
    int column) {
  return self->sizeHintForColumn(column);
}

//  void QTableView::verticalScrollbarAction(int action)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView23verticalScrollbarActionEi(
    QTableView *self,
    int action) {
  self->verticalScrollbarAction(action);
}

//  void QTableView::horizontalScrollbarAction(int action)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView25horizontalScrollbarActionEi(
    QTableView *self,
    int action) {
  self->horizontalScrollbarAction(action);
}

//  bool QTableView::isIndexHidden(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK10QTableView13isIndexHiddenERK11QModelIndex(
    const QTableView *self,
    const QModelIndex *index) {
  return self->isIndexHidden(*index);
}

//  void QTableView::selectionChanged(const QItemSelection &selected, const
//      QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView16selectionChangedERK14QItemSelectionS2_(
    QTableView *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  self->selectionChanged(*selected, *deselected);
}

//  void QTableView::currentChanged(const QModelIndex &current, const
//      QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN10QTableView14currentChangedERK11QModelIndexS2_(
    QTableView *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  self->currentChanged(*current, *previous);
}

//  int QTableView::visualIndex(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK10QTableView11visualIndexERK11QModelIndex(
    const QTableView *self,
    const QModelIndex *index) {
  return self->visualIndex(*index);
}

//  QTableViewPrivate *QTableView::d_func()
extern "C" Q_DECL_EXPORT
QTableViewPrivate *ritual_ZN10QTableView6d_funcEv(QTableView *self) {
  return self->d_func();
}

//  const QTableViewPrivate *QTableView::d_func() const
extern "C" Q_DECL_EXPORT
const QTableViewPrivate *ritual_ZNK10QTableView6d_funcEv(
    const QTableView *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQTableView, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTableView(QTableView *self, const char *key, void *call) {
  return static_cast<CuteQTableView *>(self)->take(key, call);
}

//  the method list moc wrote for QTableView, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTableView() {
  return &QTableView::staticMetaObject;
}

//  void QTableView::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView8setModelEP18QAbstractItemModel(
    QTableView *self,
    QAbstractItemModel *model) {
  self->QTableView::setModel(model);
}

//  void QTableView::setRootIndex(const QModelIndex &index)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView12setRootIndexERK11QModelIndex(
    QTableView *self,
    const QModelIndex *index) {
  self->QTableView::setRootIndex(*index);
}

//  void QTableView::setSelectionModel(QItemSelectionModel *selectionModel)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView17setSelectionModelEP19QItemSelectionModel(
    QTableView *self,
    QItemSelectionModel *selectionModel) {
  self->QTableView::setSelectionModel(selectionModel);
}

//  void QTableView::doItemsLayout()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView13doItemsLayoutEv(QTableView *self) {
  self->QTableView::doItemsLayout();
}

//  QRect QTableView::visualRect(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
QRect *ritual_own_ZNK10QTableView10visualRectERK11QModelIndex(
    const QTableView *self,
    const QModelIndex *index) {
  return new QRect(self->QTableView::visualRect(*index));
}

//  void QTableView::scrollTo(const QModelIndex &index, ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView8scrollToERK11QModelIndexN17QAbstractItemView10ScrollHintE(
    QTableView *self,
    const QModelIndex *index,
    QAbstractItemView::ScrollHint hint) {
  self->QTableView::scrollTo(*index, hint);
}

//  QModelIndex QTableView::indexAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZNK10QTableView7indexAtERK6QPoint(
    const QTableView *self,
    const QPoint *p) {
  return new QModelIndex(self->QTableView::indexAt(*p));
}

//  void QTableView::scrollContentsBy(int dx, int dy)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView16scrollContentsByEii(
    QTableView *self,
    int dx,
    int dy) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::scrollContentsBy(
      dx,
      dy);
}

//  void QTableView::initViewItemOption(QStyleOptionViewItem *option) const
extern "C" Q_DECL_EXPORT
void ritual_own_ZNK10QTableView18initViewItemOptionEP20QStyleOptionViewItem(
    const QTableView *self,
    QStyleOptionViewItem *option) {
  static_cast<const OwnQTableView *>(self)->OwnQTableView::initViewItemOption(
      option);
}

//  void QTableView::paintEvent(QPaintEvent *e)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView10paintEventEP11QPaintEvent(
    QTableView *self,
    QPaintEvent *e) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::paintEvent(e);
}

//  void QTableView::timerEvent(QTimerEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView10timerEventEP11QTimerEvent(
    QTableView *self,
    QTimerEvent *event) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::timerEvent(event);
}

#if QT_CONFIG(draganddrop)
//  void QTableView::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView9dropEventEP10QDropEvent(
    QTableView *self,
    QDropEvent *event) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  int QTableView::horizontalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTableView16horizontalOffsetEv(const QTableView *self) {
  return static_cast<const OwnQTableView *>(self)->OwnQTableView::horizontalOffset();
}

//  int QTableView::verticalOffset() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTableView14verticalOffsetEv(const QTableView *self) {
  return static_cast<const OwnQTableView *>(self)->OwnQTableView::verticalOffset();
}

//  void QTableView::setSelection(const QRect &rect,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QTableView *self,
    const QRect *rect,
    int command) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::setSelection(
      *rect,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  QRegion QTableView::visualRegionForSelection(const QItemSelection
//      &selection) const
extern "C" Q_DECL_EXPORT
QRegion *ritual_own_ZNK10QTableView24visualRegionForSelectionERK14QItemSelection(
    const QTableView *self,
    const QItemSelection *selection) {
  return new QRegion(
      static_cast<const OwnQTableView *>(self)->OwnQTableView::visualRegionForSelection(
          *selection));
}

//  void QTableView::updateGeometries()
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView16updateGeometriesEv(QTableView *self) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::updateGeometries();
}

//  QSize QTableView::viewportSizeHint() const
extern "C" Q_DECL_EXPORT
QSize *ritual_own_ZNK10QTableView16viewportSizeHintEv(
    const QTableView *self) {
  return new QSize(
      static_cast<const OwnQTableView *>(self)->OwnQTableView::viewportSizeHint());
}

//  int QTableView::sizeHintForRow(int row) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTableView14sizeHintForRowEi(
    const QTableView *self,
    int row) {
  return static_cast<const OwnQTableView *>(self)->OwnQTableView::sizeHintForRow(
      row);
}

//  int QTableView::sizeHintForColumn(int column) const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK10QTableView17sizeHintForColumnEi(
    const QTableView *self,
    int column) {
  return static_cast<const OwnQTableView *>(self)->OwnQTableView::sizeHintForColumn(
      column);
}

//  void QTableView::verticalScrollbarAction(int action)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView23verticalScrollbarActionEi(
    QTableView *self,
    int action) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::verticalScrollbarAction(
      action);
}

//  void QTableView::horizontalScrollbarAction(int action)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView25horizontalScrollbarActionEi(
    QTableView *self,
    int action) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::horizontalScrollbarAction(
      action);
}

//  bool QTableView::isIndexHidden(const QModelIndex &index) const
extern "C" Q_DECL_EXPORT
bool ritual_own_ZNK10QTableView13isIndexHiddenERK11QModelIndex(
    const QTableView *self,
    const QModelIndex *index) {
  return static_cast<const OwnQTableView *>(self)->OwnQTableView::isIndexHidden(
      *index);
}

//  void QTableView::selectionChanged(const QItemSelection &selected, const
//      QItemSelection &deselected)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView16selectionChangedERK14QItemSelectionS2_(
    QTableView *self,
    const QItemSelection *selected,
    const QItemSelection *deselected) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::selectionChanged(
      *selected,
      *deselected);
}

//  void QTableView::currentChanged(const QModelIndex &current, const
//      QModelIndex &previous)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN10QTableView14currentChangedERK11QModelIndexS2_(
    QTableView *self,
    const QModelIndex *current,
    const QModelIndex *previous) {
  static_cast<OwnQTableView *>(self)->OwnQTableView::currentChanged(
      *current,
      *previous);
}

#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-01 (finishing):
//  functions Qt calls itself taking a type Qt keeps for its class.

#if QT_CONFIG(tableview)
#if QT_CONFIG(tableview)

//  QModelIndex QTableView::moveCursor(CursorAction cursorAction,
//      Qt::KeyboardModifiers modifiers)
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_own_ZN10QTableView10moveCursorEN17QAbstractItemView12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE(
    QTableView *self,
    QAbstractItemView::CursorAction cursorAction,
    int modifiers) {
  return new QModelIndex(
      static_cast<OwnQTableView *>(self)->OwnQTableView::moveCursor(
          cursorAction,
          QFlags<Qt::KeyboardModifier>::fromInt(modifiers)));
}

#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(tableview)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(tableview)
#if QT_CONFIG(tableview)

//  QModelIndexList QTableView::selectedIndexes() const
extern "C" Q_DECL_EXPORT
QList<QModelIndex> *ritual_own_ZNK10QTableView15selectedIndexesEv(
    const QTableView *self) {
  return new QList<QModelIndex>(
      static_cast<const OwnQTableView *>(self)->OwnQTableView::selectedIndexes());
}

#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(tableview)
