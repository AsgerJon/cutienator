//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qtablewidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
#include <QtWidgets/qtablewidget.h>
#include <QtCore/qstring.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
#endif
#include <QtGui/qregion.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QTableWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQTableWidget : QTableWidget {
  using QTableWidget::event;
  using QTableWidget::mimeTypes;
  using QTableWidget::mimeData;
  using QTableWidget::dropMimeData;
  using QTableWidget::supportedDropActions;
  using QTableWidget::dropEvent;
};

//  A QTableWidget that Python can take functions over in. Every QTableWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tablewidget)
typedef bool (*CuteQTableWidgetCall0)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(tablewidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tablewidget)
typedef const QList<QString> * (*CuteQTableWidgetCall1)(const void *, int *);
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
typedef void * (*CuteQTableWidgetCall2)(const void *, const QList<QTableWidgetItem *> *, int *);
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
typedef bool (*CuteQTableWidgetCall3)(const void *, int, int, const QMimeData *, int, int *);
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
typedef int (*CuteQTableWidgetCall4)(const void *, int *);
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(tablewidget)
typedef void (*CuteQTableWidgetCall5)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tablewidget)
typedef void (*CuteQTableWidgetCall6)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall7)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall8)(const void *, QItemSelectionModel *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall9)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QRect * (*CuteQTableWidgetCall10)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall11)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QModelIndex * (*CuteQTableWidgetCall12)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall13)(const void *, int, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall14)(const void *, QStyleOptionViewItem *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall15)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(tableview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall16)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableWidgetCall17)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableWidgetCall18)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QModelIndex * (*CuteQTableWidgetCall19)(const void *, int, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall20)(const void *, const QRect *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QRegion * (*CuteQTableWidgetCall21)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef const QList<QModelIndex> * (*CuteQTableWidgetCall22)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall23)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
typedef const QSize * (*CuteQTableWidgetCall24)(const void *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableWidgetCall25)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef int (*CuteQTableWidgetCall26)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall27)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall28)(const void *, int, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef bool (*CuteQTableWidgetCall29)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall30)(const void *, const QItemSelection *, const QItemSelection *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
typedef void (*CuteQTableWidgetCall31)(const void *, const QModelIndex *, const QModelIndex *, int *);
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall32)(const void *, const QString *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void * (*CuteQTableWidgetCall33)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef const QVariant * (*CuteQTableWidgetCall34)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall35)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall36)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall37)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall38)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall39)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall40)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall41)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall42)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall43)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall44)(const void *, QWidget *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall45)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall46)(const void *, QObject *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableWidgetCall47)(const void *, const QModelIndex *, int, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQTableWidgetCall48)(const void *, const QModelIndex *, const QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
typedef void (*CuteQTableWidgetCall49)(const void *, int, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableWidgetCall50)(const void *, bool, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableWidgetCall51)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall52)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall53)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall54)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall55)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall56)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall57)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall58)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall59)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall60)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall61)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall62)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQTableWidgetCall63)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQTableWidgetCall64)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQTableWidgetCall65)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQTableWidgetCall66)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTableWidgetCall67)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTableWidgetCall68)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQTableWidgetCall69)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQTableWidgetCall70)(const void *, QEvent *, int *);
typedef void (*CuteQTableWidgetCall71)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQTableWidgetCall72)(const void *, int *);
typedef void (*CuteQTableWidgetCall73)(const void *, bool, int *);
typedef int (*CuteQTableWidgetCall74)(const void *, int, int *);
typedef bool (*CuteQTableWidgetCall75)(const void *, int *);
typedef void * (*CuteQTableWidgetCall76)(const void *, int *);
typedef void (*CuteQTableWidgetCall77)(const void *, QKeyEvent *, int *);
typedef void (*CuteQTableWidgetCall78)(const void *, QEnterEvent *, int *);
typedef void (*CuteQTableWidgetCall79)(const void *, QEvent *, int *);
typedef void (*CuteQTableWidgetCall80)(const void *, QMoveEvent *, int *);
typedef void (*CuteQTableWidgetCall81)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQTableWidgetCall82)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQTableWidgetCall83)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
typedef void (*CuteQTableWidgetCall84)(const void *, QShowEvent *, int *);
typedef void (*CuteQTableWidgetCall85)(const void *, QHideEvent *, int *);
typedef bool (*CuteQTableWidgetCall86)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQTableWidgetCall87)(const void *, int, int *);
typedef void (*CuteQTableWidgetCall88)(const void *, QPainter *, int *);
typedef void * (*CuteQTableWidgetCall89)(const void *, QPoint *, int *);
typedef void * (*CuteQTableWidgetCall90)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableWidgetCall91)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableWidgetCall92)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableWidgetCall93)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQTableWidgetCall94)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQTableWidget : public QTableWidget {
public:
  using QTableWidget::QTableWidget;
  void *taken[95] = {};

  bool take(const char *key, void *call) {
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZNK12QTableWidget9mimeTypesEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZNK12QTableWidget8mimeDataERK5QListIP16QTableWidgetItemE")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZN12QTableWidget12dropMimeDataEiiPK9QMimeDataN2Qt10DropActionE")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZNK12QTableWidget20supportedDropActionsEv")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tablewidget)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8setModelEP18QAbstractItemModel")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setRootIndexERK11QModelIndex")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView17setSelectionModelEP19QItemSelectionModel")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView13doItemsLayoutEv")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView10visualRectERK11QModelIndex")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8scrollToERK11QModelIndexNS_10ScrollHintE")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView7indexAtERK6QPoint")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea16scrollContentsByEii")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView18initViewItemOptionEP20QStyleOptionViewItem")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16horizontalOffsetEv")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14verticalOffsetEv")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10moveCursorENS_12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView24visualRegionForSelectionERK14QItemSelection")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView15selectedIndexesEv")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateGeometriesEv")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK19QAbstractScrollArea16viewportSizeHintEv")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14sizeHintForRowEi")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView17sizeHintForColumnEi")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView23verticalScrollbarActionEi")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView25horizontalScrollbarActionEi")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView13isIndexHiddenERK11QModelIndex")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16selectionChangedERK14QItemSelectionS2_")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14currentChangedERK11QModelIndexS2_")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(tableview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14keyboardSearchERK7QString")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView20itemDelegateForIndexERK11QModelIndex")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView5resetEv")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9selectAllEv")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11dataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12rowsInsertedERK11QModelIndexii")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView20rowsAboutToBeRemovedERK11QModelIndexii")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateEditorDataEv")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView22updateEditorGeometriesEv")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView29verticalScrollbarValueChangedEi")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView31horizontalScrollbarValueChangedEi")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11closeEditorEP7QWidgetN21QAbstractItemDelegate11EndEditHintE")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10commitDataEP7QWidget")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView15editorDestroyedEP7QObject")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView4editERK11QModelIndexNS_11EditTriggerEP6QEvent")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16selectionCommandERK11QModelIndexPK6QEvent")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9startDragE6QFlagsIN2Qt10DropActionEE")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13viewportEventEP6QEvent")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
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
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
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
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[61] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[62] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[63] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[64] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[65] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[66] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13setupViewportEP7QWidget")) {
      taken[67] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[68] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN7QWidget16contextMenuEventEP17QContextMenuEvent")) {
      taken[69] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
    if (!std::strcmp(key, "_ZN7QWidget11changeEventEP6QEvent")) {
      taken[70] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK6QFrame15initStyleOptionEP17QStyleOptionFrame")) {
      taken[71] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice7devTypeEv")) {
      taken[72] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10setVisibleEb")) {
      taken[73] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget14heightForWidthEi")) {
      taken[74] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK7QWidget17hasHeightForWidthEv")) {
      taken[75] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11paintEngineEv")) {
      taken[76] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget15keyReleaseEventEP9QKeyEvent")) {
      taken[77] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10enterEventEP11QEnterEvent")) {
      taken[78] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10leaveEventEP6QEvent")) {
      taken[79] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9moveEventEP10QMoveEvent")) {
      taken[80] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget10closeEventEP11QCloseEvent")) {
      taken[81] = call;
      return true;
    }
#if QT_CONFIG(tabletevent)
    if (!std::strcmp(key, "_ZN7QWidget11tabletEventEP12QTabletEvent")) {
      taken[82] = call;
      return true;
    }
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget11actionEventEP12QActionEvent")) {
      taken[83] = call;
      return true;
    }
#endif  // !defined(QT_NO_ACTION)
    if (!std::strcmp(key, "_ZN7QWidget9showEventEP10QShowEvent")) {
      taken[84] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget9hideEventEP10QHideEvent")) {
      taken[85] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZN7QWidget11nativeEventERK10QByteArrayPvPx")) {
      taken[86] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice6metricENS_17PaintDeviceMetricE")) {
      taken[87] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice11initPainterEP8QPainter")) {
      taken[88] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice10redirectedEP6QPoint")) {
      taken[89] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK12QPaintDevice13sharedPainterEv")) {
      taken[90] = call;
      return true;
    }
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject10childEventEP11QChildEvent")) {
      taken[91] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject11customEventEP6QEvent")) {
      taken[92] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject13connectNotifyERK11QMetaMethod")) {
      taken[93] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
    if (!std::strcmp(key, "_ZN7QObject16disconnectNotifyERK11QMetaMethod")) {
      taken[94] = call;
      return true;
    }
#endif  // !defined(QT_NO_QOBJECT)
    return false;
  }

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(tablewidget)
  //  bool QTableWidget::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall0 cuteCall = reinterpret_cast<CuteQTableWidgetCall0>(taken[0]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTableWidget::event(e);
  }
#endif  // QT_CONFIG(tablewidget)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(tablewidget)
  //  QStringList QTableWidget::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall1 cuteCall = reinterpret_cast<CuteQTableWidgetCall1>(taken[1]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QTableWidget::mimeTypes();
  }
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(tablewidget)
  //  QMimeData *QTableWidget::mimeData(const QList<QTableWidgetItem *>
  //      &items) const
  QMimeData *mimeData(
      const QList<QTableWidgetItem *> &items) const override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall2 cuteCall = reinterpret_cast<CuteQTableWidgetCall2>(taken[2]);
      void * cuteGiven = cuteCall(this, &items, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QTableWidget::mimeData(items);
  }
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(tablewidget)
  //  bool QTableWidget::dropMimeData(int row, int column, const QMimeData
  //      *data, Qt::DropAction action)
  bool dropMimeData(
      int row,
      int column,
      const QMimeData *data,
      Qt::DropAction action) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall3 cuteCall = reinterpret_cast<CuteQTableWidgetCall3>(taken[3]);
      bool cuteGiven = cuteCall(this, row, column, data, static_cast<int>(action), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QTableWidget::dropMimeData(row, column, data, action);
  }
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(tablewidget)
  //  Qt::DropActions QTableWidget::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall4 cuteCall = reinterpret_cast<CuteQTableWidgetCall4>(taken[4]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QTableWidget::supportedDropActions();
  }
#endif  // QT_CONFIG(tablewidget)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(tablewidget)
  //  void QTableWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall5 cuteCall = reinterpret_cast<CuteQTableWidgetCall5>(taken[5]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tablewidget)
  //  void QTableWidget::setModel(QAbstractItemModel *model)
  void setModel(QAbstractItemModel *model) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall6 cuteCall = reinterpret_cast<CuteQTableWidgetCall6>(taken[6]);
      cuteCall(this, model, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableWidget::setModel(model);
  }
#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  void QTableView::setRootIndex(const QModelIndex &index)
  void setRootIndex(const QModelIndex &index) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall7 cuteCall = reinterpret_cast<CuteQTableWidgetCall7>(taken[7]);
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
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall8 cuteCall = reinterpret_cast<CuteQTableWidgetCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall9 cuteCall = reinterpret_cast<CuteQTableWidgetCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall10 cuteCall = reinterpret_cast<CuteQTableWidgetCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall11 cuteCall = reinterpret_cast<CuteQTableWidgetCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall12 cuteCall = reinterpret_cast<CuteQTableWidgetCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall13 cuteCall = reinterpret_cast<CuteQTableWidgetCall13>(taken[13]);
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
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall14 cuteCall = reinterpret_cast<CuteQTableWidgetCall14>(taken[14]);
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
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall15 cuteCall = reinterpret_cast<CuteQTableWidgetCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall16 cuteCall = reinterpret_cast<CuteQTableWidgetCall16>(taken[16]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QTableView::timerEvent(event);
  }
#endif  // QT_CONFIG(tableview)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(tableview)
  //  int QTableView::horizontalOffset() const
  int horizontalOffset() const override {
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall17 cuteCall = reinterpret_cast<CuteQTableWidgetCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall18 cuteCall = reinterpret_cast<CuteQTableWidgetCall18>(taken[18]);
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
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall19 cuteCall = reinterpret_cast<CuteQTableWidgetCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall20 cuteCall = reinterpret_cast<CuteQTableWidgetCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall21 cuteCall = reinterpret_cast<CuteQTableWidgetCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall22 cuteCall = reinterpret_cast<CuteQTableWidgetCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall23 cuteCall = reinterpret_cast<CuteQTableWidgetCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall24 cuteCall = reinterpret_cast<CuteQTableWidgetCall24>(taken[24]);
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
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall25 cuteCall = reinterpret_cast<CuteQTableWidgetCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall26 cuteCall = reinterpret_cast<CuteQTableWidgetCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall27 cuteCall = reinterpret_cast<CuteQTableWidgetCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall28 cuteCall = reinterpret_cast<CuteQTableWidgetCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall29 cuteCall = reinterpret_cast<CuteQTableWidgetCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall30 cuteCall = reinterpret_cast<CuteQTableWidgetCall30>(taken[30]);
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
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall31 cuteCall = reinterpret_cast<CuteQTableWidgetCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall32 cuteCall = reinterpret_cast<CuteQTableWidgetCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall33 cuteCall = reinterpret_cast<CuteQTableWidgetCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall34 cuteCall = reinterpret_cast<CuteQTableWidgetCall34>(taken[34]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemView::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::reset()
  void reset() override {
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall35 cuteCall = reinterpret_cast<CuteQTableWidgetCall35>(taken[35]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::reset();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::selectAll()
  void selectAll() override {
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall36 cuteCall = reinterpret_cast<CuteQTableWidgetCall36>(taken[36]);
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
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall37 cuteCall = reinterpret_cast<CuteQTableWidgetCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall38 cuteCall = reinterpret_cast<CuteQTableWidgetCall38>(taken[38]);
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
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall39 cuteCall = reinterpret_cast<CuteQTableWidgetCall39>(taken[39]);
      cuteCall(this, &parent, start, end, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::rowsAboutToBeRemoved(parent, start, end);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorData()
  void updateEditorData() override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall40 cuteCall = reinterpret_cast<CuteQTableWidgetCall40>(taken[40]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorData();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorGeometries()
  void updateEditorGeometries() override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall41 cuteCall = reinterpret_cast<CuteQTableWidgetCall41>(taken[41]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorGeometries();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::verticalScrollbarValueChanged(int value)
  void verticalScrollbarValueChanged(int value) override {
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall42 cuteCall = reinterpret_cast<CuteQTableWidgetCall42>(taken[42]);
      cuteCall(this, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::verticalScrollbarValueChanged(value);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::horizontalScrollbarValueChanged(int value)
  void horizontalScrollbarValueChanged(int value) override {
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall43 cuteCall = reinterpret_cast<CuteQTableWidgetCall43>(taken[43]);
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
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall44 cuteCall = reinterpret_cast<CuteQTableWidgetCall44>(taken[44]);
      cuteCall(this, editor, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::closeEditor(editor, hint);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::commitData(QWidget *editor)
  void commitData(QWidget *editor) override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall45 cuteCall = reinterpret_cast<CuteQTableWidgetCall45>(taken[45]);
      cuteCall(this, editor, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::commitData(editor);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::editorDestroyed(QObject *editor)
  void editorDestroyed(QObject *editor) override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall46 cuteCall = reinterpret_cast<CuteQTableWidgetCall46>(taken[46]);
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
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall47 cuteCall = reinterpret_cast<CuteQTableWidgetCall47>(taken[47]);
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
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall48 cuteCall = reinterpret_cast<CuteQTableWidgetCall48>(taken[48]);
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
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall49 cuteCall = reinterpret_cast<CuteQTableWidgetCall49>(taken[49]);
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
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall50 cuteCall = reinterpret_cast<CuteQTableWidgetCall50>(taken[50]);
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
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall51 cuteCall = reinterpret_cast<CuteQTableWidgetCall51>(taken[51]);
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
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall52 cuteCall = reinterpret_cast<CuteQTableWidgetCall52>(taken[52]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mousePressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseMoveEvent(QMouseEvent *event)
  void mouseMoveEvent(QMouseEvent *event) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall53 cuteCall = reinterpret_cast<CuteQTableWidgetCall53>(taken[53]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mouseMoveEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseReleaseEvent(QMouseEvent *event)
  void mouseReleaseEvent(QMouseEvent *event) override {
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall54 cuteCall = reinterpret_cast<CuteQTableWidgetCall54>(taken[54]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mouseReleaseEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall55 cuteCall = reinterpret_cast<CuteQTableWidgetCall55>(taken[55]);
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
      CuteQTableWidgetCall56 cuteCall = reinterpret_cast<CuteQTableWidgetCall56>(taken[56]);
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
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall57 cuteCall = reinterpret_cast<CuteQTableWidgetCall57>(taken[57]);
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
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall58 cuteCall = reinterpret_cast<CuteQTableWidgetCall58>(taken[58]);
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
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall59 cuteCall = reinterpret_cast<CuteQTableWidgetCall59>(taken[59]);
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
      CuteQTableWidgetCall60 cuteCall = reinterpret_cast<CuteQTableWidgetCall60>(taken[60]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusOutEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall61 cuteCall = reinterpret_cast<CuteQTableWidgetCall61>(taken[61]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::keyPressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::resizeEvent(QResizeEvent *event)
  void resizeEvent(QResizeEvent *event) override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall62 cuteCall = reinterpret_cast<CuteQTableWidgetCall62>(taken[62]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::resizeEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall63 cuteCall = reinterpret_cast<CuteQTableWidgetCall63>(taken[63]);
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
    if (taken[64]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall64 cuteCall = reinterpret_cast<CuteQTableWidgetCall64>(taken[64]);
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
    if (taken[65]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall65 cuteCall = reinterpret_cast<CuteQTableWidgetCall65>(taken[65]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::minimumSizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::sizeHint() const
  QSize sizeHint() const override {
    if (taken[66]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall66 cuteCall = reinterpret_cast<CuteQTableWidgetCall66>(taken[66]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::sizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::setupViewport(QWidget *viewport)
  void setupViewport(QWidget *viewport) override {
    if (taken[67]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall67 cuteCall = reinterpret_cast<CuteQTableWidgetCall67>(taken[67]);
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
    if (taken[68]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall68 cuteCall = reinterpret_cast<CuteQTableWidgetCall68>(taken[68]);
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
    if (taken[69]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall69 cuteCall = reinterpret_cast<CuteQTableWidgetCall69>(taken[69]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractScrollArea::contextMenuEvent(a0);
  }
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)

  //  void QFrame::changeEvent(QEvent *a0)
  void changeEvent(QEvent *a0) override {
    if (taken[70]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall70 cuteCall = reinterpret_cast<CuteQTableWidgetCall70>(taken[70]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::changeEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[71]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall71 cuteCall = reinterpret_cast<CuteQTableWidgetCall71>(taken[71]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[72]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall72 cuteCall = reinterpret_cast<CuteQTableWidgetCall72>(taken[72]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[73]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall73 cuteCall = reinterpret_cast<CuteQTableWidgetCall73>(taken[73]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[74]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall74 cuteCall = reinterpret_cast<CuteQTableWidgetCall74>(taken[74]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[75]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall75 cuteCall = reinterpret_cast<CuteQTableWidgetCall75>(taken[75]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[76]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall76 cuteCall = reinterpret_cast<CuteQTableWidgetCall76>(taken[76]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[77]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall77 cuteCall = reinterpret_cast<CuteQTableWidgetCall77>(taken[77]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[78]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall78 cuteCall = reinterpret_cast<CuteQTableWidgetCall78>(taken[78]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[79]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall79 cuteCall = reinterpret_cast<CuteQTableWidgetCall79>(taken[79]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[80]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall80 cuteCall = reinterpret_cast<CuteQTableWidgetCall80>(taken[80]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[81]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall81 cuteCall = reinterpret_cast<CuteQTableWidgetCall81>(taken[81]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::closeEvent(event);
  }

#if QT_CONFIG(tabletevent)
  //  void QWidget::tabletEvent(QTabletEvent *event)
  void tabletEvent(QTabletEvent *event) override {
    if (taken[82]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall82 cuteCall = reinterpret_cast<CuteQTableWidgetCall82>(taken[82]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::tabletEvent(event);
  }
#endif  // QT_CONFIG(tabletevent)

#if !defined(QT_NO_ACTION)
  //  void QWidget::actionEvent(QActionEvent *event)
  void actionEvent(QActionEvent *event) override {
    if (taken[83]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall83 cuteCall = reinterpret_cast<CuteQTableWidgetCall83>(taken[83]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::actionEvent(event);
  }
#endif  // !defined(QT_NO_ACTION)

  //  void QWidget::showEvent(QShowEvent *event)
  void showEvent(QShowEvent *event) override {
    if (taken[84]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall84 cuteCall = reinterpret_cast<CuteQTableWidgetCall84>(taken[84]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[85]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall85 cuteCall = reinterpret_cast<CuteQTableWidgetCall85>(taken[85]);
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
    if (taken[86]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall86 cuteCall = reinterpret_cast<CuteQTableWidgetCall86>(taken[86]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[87]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall87 cuteCall = reinterpret_cast<CuteQTableWidgetCall87>(taken[87]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[88]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall88 cuteCall = reinterpret_cast<CuteQTableWidgetCall88>(taken[88]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[89]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall89 cuteCall = reinterpret_cast<CuteQTableWidgetCall89>(taken[89]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[90]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall90 cuteCall = reinterpret_cast<CuteQTableWidgetCall90>(taken[90]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPainter *>(cuteGiven);
    }
    return QWidget::sharedPainter();
  }

#if !defined(QT_NO_QOBJECT)
  //  void QObject::childEvent(QChildEvent *event)
  void childEvent(QChildEvent *event) override {
    if (taken[91]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall91 cuteCall = reinterpret_cast<CuteQTableWidgetCall91>(taken[91]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::childEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::customEvent(QEvent *event)
  void customEvent(QEvent *event) override {
    if (taken[92]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall92 cuteCall = reinterpret_cast<CuteQTableWidgetCall92>(taken[92]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::customEvent(event);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::connectNotify(const QMetaMethod &signal)
  void connectNotify(const QMetaMethod &signal) override {
    if (taken[93]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall93 cuteCall = reinterpret_cast<CuteQTableWidgetCall93>(taken[93]);
      cuteCall(this, &signal, &cuteHandled);
      if (cuteHandled) return;
    }
    QObject::connectNotify(signal);
  }
#endif  // !defined(QT_NO_QOBJECT)

#if !defined(QT_NO_QOBJECT)
  //  void QObject::disconnectNotify(const QMetaMethod &signal)
  void disconnectNotify(const QMetaMethod &signal) override {
    if (taken[94]) {
      int cuteHandled = 0;
      CuteQTableWidgetCall94 cuteCall = reinterpret_cast<CuteQTableWidgetCall94>(taken[94]);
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
    return cuteClassMeta ? cuteClassMeta : QTableWidget::metaObject();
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
    return QTableWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QTableWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK12QTableWidget10metaObjectEv(
    const QTableWidget *self) {
  return self->metaObject();
}

//  void *QTableWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN12QTableWidget11qt_metacastEPKc(
    QTableWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QTableWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN12QTableWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QTableWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QTableWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN12QTableWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QTableWidget::tr(s, c, n));
}

//  QTableWidget::QTableWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QTableWidget *ritual_ZN12QTableWidgetC1EP7QWidget(QWidget *parent) {
  return new CuteQTableWidget(parent);
}

//  QTableWidget::QTableWidget(int rows, int columns, QWidget *parent)
extern "C" Q_DECL_EXPORT
QTableWidget *ritual_ZN12QTableWidgetC1EiiP7QWidget(
    int rows,
    int columns,
    QWidget *parent) {
  return new CuteQTableWidget(rows, columns, parent);
}

//  QTableWidget::~QTableWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidgetD1Ev(QTableWidget *self) {
  delete self;
}

//  void QTableWidget::setRowCount(int rows)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11setRowCountEi(QTableWidget *self, int rows) {
  self->setRowCount(rows);
}

//  int QTableWidget::rowCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget8rowCountEv(const QTableWidget *self) {
  return self->rowCount();
}

//  void QTableWidget::setColumnCount(int columns)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget14setColumnCountEi(
    QTableWidget *self,
    int columns) {
  self->setColumnCount(columns);
}

//  int QTableWidget::columnCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget11columnCountEv(const QTableWidget *self) {
  return self->columnCount();
}

//  int QTableWidget::row(const QTableWidgetItem *item) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget3rowEPK16QTableWidgetItem(
    const QTableWidget *self,
    const QTableWidgetItem *item) {
  return self->row(item);
}

//  int QTableWidget::column(const QTableWidgetItem *item) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget6columnEPK16QTableWidgetItem(
    const QTableWidget *self,
    const QTableWidgetItem *item) {
  return self->column(item);
}

//  QTableWidgetItem *QTableWidget::item(int row, int column) const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK12QTableWidget4itemEii(
    const QTableWidget *self,
    int row,
    int column) {
  return self->item(row, column);
}

//  void QTableWidget::setItem(int row, int column, QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget7setItemEiiP16QTableWidgetItem(
    QTableWidget *self,
    int row,
    int column,
    QTableWidgetItem *item) {
  self->setItem(row, column, item);
}

//  QTableWidgetItem *QTableWidget::takeItem(int row, int column)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN12QTableWidget8takeItemEii(
    QTableWidget *self,
    int row,
    int column) {
  return self->takeItem(row, column);
}

//  QList<QTableWidgetItem *> QTableWidget::items(const QMimeData *data)
//      const
extern "C" Q_DECL_EXPORT
QList<QTableWidgetItem *> *ritual_ZNK12QTableWidget5itemsEPK9QMimeData(
    const QTableWidget *self,
    const QMimeData *data) {
  return new QList<QTableWidgetItem *>(self->items(data));
}

//  QModelIndex QTableWidget::indexFromItem(const QTableWidgetItem *item)
//      const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK12QTableWidget13indexFromItemEPK16QTableWidgetItem(
    const QTableWidget *self,
    const QTableWidgetItem *item) {
  return new QModelIndex(self->indexFromItem(item));
}

//  QTableWidgetItem *QTableWidget::itemFromIndex(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK12QTableWidget13itemFromIndexERK11QModelIndex(
    const QTableWidget *self,
    const QModelIndex *index) {
  return self->itemFromIndex(*index);
}

//  QTableWidgetItem *QTableWidget::verticalHeaderItem(int row) const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK12QTableWidget18verticalHeaderItemEi(
    const QTableWidget *self,
    int row) {
  return self->verticalHeaderItem(row);
}

//  void QTableWidget::setVerticalHeaderItem(int row, QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget21setVerticalHeaderItemEiP16QTableWidgetItem(
    QTableWidget *self,
    int row,
    QTableWidgetItem *item) {
  self->setVerticalHeaderItem(row, item);
}

//  QTableWidgetItem *QTableWidget::takeVerticalHeaderItem(int row)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN12QTableWidget22takeVerticalHeaderItemEi(
    QTableWidget *self,
    int row) {
  return self->takeVerticalHeaderItem(row);
}

//  QTableWidgetItem *QTableWidget::horizontalHeaderItem(int column) const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK12QTableWidget20horizontalHeaderItemEi(
    const QTableWidget *self,
    int column) {
  return self->horizontalHeaderItem(column);
}

//  void QTableWidget::setHorizontalHeaderItem(int column, QTableWidgetItem
//      *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget23setHorizontalHeaderItemEiP16QTableWidgetItem(
    QTableWidget *self,
    int column,
    QTableWidgetItem *item) {
  self->setHorizontalHeaderItem(column, item);
}

//  QTableWidgetItem *QTableWidget::takeHorizontalHeaderItem(int column)
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZN12QTableWidget24takeHorizontalHeaderItemEi(
    QTableWidget *self,
    int column) {
  return self->takeHorizontalHeaderItem(column);
}

//  void QTableWidget::setVerticalHeaderLabels(const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget23setVerticalHeaderLabelsERK5QListI7QStringE(
    QTableWidget *self,
    const QList<QString> *labels) {
  self->setVerticalHeaderLabels(*labels);
}

//  void QTableWidget::setHorizontalHeaderLabels(const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget25setHorizontalHeaderLabelsERK5QListI7QStringE(
    QTableWidget *self,
    const QList<QString> *labels) {
  self->setHorizontalHeaderLabels(*labels);
}

//  int QTableWidget::currentRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget10currentRowEv(const QTableWidget *self) {
  return self->currentRow();
}

//  int QTableWidget::currentColumn() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget13currentColumnEv(const QTableWidget *self) {
  return self->currentColumn();
}

//  QTableWidgetItem *QTableWidget::currentItem() const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK12QTableWidget11currentItemEv(
    const QTableWidget *self) {
  return self->currentItem();
}

//  void QTableWidget::setCurrentItem(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget14setCurrentItemEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->setCurrentItem(item);
}

//  void QTableWidget::setCurrentItem(QTableWidgetItem *item,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget14setCurrentItemEP16QTableWidgetItem6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QTableWidget *self,
    QTableWidgetItem *item,
    int command) {
  self->setCurrentItem(
      item,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QTableWidget::setCurrentCell(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget14setCurrentCellEii(
    QTableWidget *self,
    int row,
    int column) {
  self->setCurrentCell(row, column);
}

//  void QTableWidget::setCurrentCell(int row, int column,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget14setCurrentCellEii6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QTableWidget *self,
    int row,
    int column,
    int command) {
  self->setCurrentCell(
      row,
      column,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  void QTableWidget::sortItems(int column, Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget9sortItemsEiN2Qt9SortOrderE(
    QTableWidget *self,
    int column,
    Qt::SortOrder order) {
  self->sortItems(column, order);
}

//  void QTableWidget::setSortingEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget17setSortingEnabledEb(
    QTableWidget *self,
    bool enable) {
  self->setSortingEnabled(enable);
}

//  bool QTableWidget::isSortingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QTableWidget16isSortingEnabledEv(const QTableWidget *self) {
  return self->isSortingEnabled();
}

//  void QTableWidget::editItem(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget8editItemEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->editItem(item);
}

//  void QTableWidget::openPersistentEditor(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget20openPersistentEditorEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->openPersistentEditor(item);
}

//  void QTableWidget::closePersistentEditor(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget21closePersistentEditorEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->closePersistentEditor(item);
}

//  bool QTableWidget::isPersistentEditorOpen(QTableWidgetItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK12QTableWidget22isPersistentEditorOpenEP16QTableWidgetItem(
    const QTableWidget *self,
    QTableWidgetItem *item) {
  return self->isPersistentEditorOpen(item);
}

//  QWidget *QTableWidget::cellWidget(int row, int column) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK12QTableWidget10cellWidgetEii(
    const QTableWidget *self,
    int row,
    int column) {
  return self->cellWidget(row, column);
}

//  void QTableWidget::setCellWidget(int row, int column, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget13setCellWidgetEiiP7QWidget(
    QTableWidget *self,
    int row,
    int column,
    QWidget *widget) {
  self->setCellWidget(row, column, widget);
}

//  void QTableWidget::removeCellWidget(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget16removeCellWidgetEii(
    QTableWidget *self,
    int row,
    int column) {
  self->removeCellWidget(row, column);
}

//  void QTableWidget::setRangeSelected(const QTableWidgetSelectionRange
//      &range, bool select)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget16setRangeSelectedERK26QTableWidgetSelectionRangeb(
    QTableWidget *self,
    const QTableWidgetSelectionRange *range,
    bool select) {
  self->setRangeSelected(*range, select);
}

//  QList<QTableWidgetSelectionRange> QTableWidget::selectedRanges() const
extern "C" Q_DECL_EXPORT
QList<QTableWidgetSelectionRange> *ritual_ZNK12QTableWidget14selectedRangesEv(
    const QTableWidget *self) {
  return new QList<QTableWidgetSelectionRange>(self->selectedRanges());
}

//  QList<QTableWidgetItem *> QTableWidget::selectedItems() const
extern "C" Q_DECL_EXPORT
QList<QTableWidgetItem *> *ritual_ZNK12QTableWidget13selectedItemsEv(
    const QTableWidget *self) {
  return new QList<QTableWidgetItem *>(self->selectedItems());
}

//  QList<QTableWidgetItem *> QTableWidget::findItems(const QString &text,
//      Qt::MatchFlags flags) const
extern "C" Q_DECL_EXPORT
QList<QTableWidgetItem *> *ritual_ZNK12QTableWidget9findItemsERK7QString6QFlagsIN2Qt9MatchFlagEE(
    const QTableWidget *self,
    const QString *text,
    int flags) {
  return new QList<QTableWidgetItem *>(
      self->findItems(
          *text,
          QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  int QTableWidget::visualRow(int logicalRow) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget9visualRowEi(
    const QTableWidget *self,
    int logicalRow) {
  return self->visualRow(logicalRow);
}

//  int QTableWidget::visualColumn(int logicalColumn) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget12visualColumnEi(
    const QTableWidget *self,
    int logicalColumn) {
  return self->visualColumn(logicalColumn);
}

//  QTableWidgetItem *QTableWidget::itemAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK12QTableWidget6itemAtERK6QPoint(
    const QTableWidget *self,
    const QPoint *p) {
  return self->itemAt(*p);
}

//  QTableWidgetItem *QTableWidget::itemAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QTableWidgetItem *ritual_ZNK12QTableWidget6itemAtEii(
    const QTableWidget *self,
    int x,
    int y) {
  return self->itemAt(x, y);
}

//  QRect QTableWidget::visualItemRect(const QTableWidgetItem *item) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK12QTableWidget14visualItemRectEPK16QTableWidgetItem(
    const QTableWidget *self,
    const QTableWidgetItem *item) {
  return new QRect(self->visualItemRect(item));
}

//  const QTableWidgetItem *QTableWidget::itemPrototype() const
extern "C" Q_DECL_EXPORT
const QTableWidgetItem *ritual_ZNK12QTableWidget13itemPrototypeEv(
    const QTableWidget *self) {
  return self->itemPrototype();
}

//  void QTableWidget::setItemPrototype(const QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget16setItemPrototypeEPK16QTableWidgetItem(
    QTableWidget *self,
    const QTableWidgetItem *item) {
  self->setItemPrototype(item);
}

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QTableWidget::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget20supportedDragActionsEv(
    const QTableWidget *self) {
  return static_cast<int>(self->supportedDragActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QTableWidget::setSupportedDragActions(Qt::DropActions actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget23setSupportedDragActionsE6QFlagsIN2Qt10DropActionEE(
    QTableWidget *self,
    int actions) {
  self->setSupportedDragActions(QFlags<Qt::DropAction>::fromInt(actions));
}
#endif  // QT_CONFIG(draganddrop)

//  void QTableWidget::scrollToItem(const QTableWidgetItem *item,
//      QAbstractItemView::ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget12scrollToItemEPK16QTableWidgetItemN17QAbstractItemView10ScrollHintE(
    QTableWidget *self,
    const QTableWidgetItem *item,
    QAbstractItemView::ScrollHint hint) {
  self->scrollToItem(item, hint);
}

//  void QTableWidget::insertRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget9insertRowEi(QTableWidget *self, int row) {
  self->insertRow(row);
}

//  void QTableWidget::insertColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget12insertColumnEi(
    QTableWidget *self,
    int column) {
  self->insertColumn(column);
}

//  void QTableWidget::removeRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget9removeRowEi(QTableWidget *self, int row) {
  self->removeRow(row);
}

//  void QTableWidget::removeColumn(int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget12removeColumnEi(
    QTableWidget *self,
    int column) {
  self->removeColumn(column);
}

//  void QTableWidget::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget5clearEv(QTableWidget *self) {
  self->clear();
}

//  void QTableWidget::clearContents()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget13clearContentsEv(QTableWidget *self) {
  self->clearContents();
}

//  void QTableWidget::itemPressed(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11itemPressedEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->itemPressed(item);
}

//  void QTableWidget::itemClicked(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11itemClickedEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->itemClicked(item);
}

//  void QTableWidget::itemDoubleClicked(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget17itemDoubleClickedEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->itemDoubleClicked(item);
}

//  void QTableWidget::itemActivated(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget13itemActivatedEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->itemActivated(item);
}

//  void QTableWidget::itemEntered(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11itemEnteredEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->itemEntered(item);
}

//  void QTableWidget::itemChanged(QTableWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11itemChangedEP16QTableWidgetItem(
    QTableWidget *self,
    QTableWidgetItem *item) {
  self->itemChanged(item);
}

//  void QTableWidget::currentItemChanged(QTableWidgetItem *current,
//      QTableWidgetItem *previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget18currentItemChangedEP16QTableWidgetItemS1_(
    QTableWidget *self,
    QTableWidgetItem *current,
    QTableWidgetItem *previous) {
  self->currentItemChanged(current, previous);
}

//  void QTableWidget::itemSelectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget20itemSelectionChangedEv(QTableWidget *self) {
  self->itemSelectionChanged();
}

//  void QTableWidget::cellPressed(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11cellPressedEii(
    QTableWidget *self,
    int row,
    int column) {
  self->cellPressed(row, column);
}

//  void QTableWidget::cellClicked(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11cellClickedEii(
    QTableWidget *self,
    int row,
    int column) {
  self->cellClicked(row, column);
}

//  void QTableWidget::cellDoubleClicked(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget17cellDoubleClickedEii(
    QTableWidget *self,
    int row,
    int column) {
  self->cellDoubleClicked(row, column);
}

//  void QTableWidget::cellActivated(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget13cellActivatedEii(
    QTableWidget *self,
    int row,
    int column) {
  self->cellActivated(row, column);
}

//  void QTableWidget::cellEntered(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11cellEnteredEii(
    QTableWidget *self,
    int row,
    int column) {
  self->cellEntered(row, column);
}

//  void QTableWidget::cellChanged(int row, int column)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget11cellChangedEii(
    QTableWidget *self,
    int row,
    int column) {
  self->cellChanged(row, column);
}

//  void QTableWidget::currentCellChanged(int currentRow, int currentColumn,
//      int previousRow, int previousColumn)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget18currentCellChangedEiiii(
    QTableWidget *self,
    int currentRow,
    int currentColumn,
    int previousRow,
    int previousColumn) {
  self->currentCellChanged(
      currentRow,
      currentColumn,
      previousRow,
      previousColumn);
}

//  bool QTableWidget::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QTableWidget5eventEP6QEvent(QTableWidget *self, QEvent *e) {
  return self->event(e);
}

//  QStringList QTableWidget::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK12QTableWidget9mimeTypesEv(
    const QTableWidget *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QTableWidget::mimeData(const QList<QTableWidgetItem *> &items)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK12QTableWidget8mimeDataERK5QListIP16QTableWidgetItemE(
    const QTableWidget *self,
    const QList<QTableWidgetItem *> *items) {
  return self->mimeData(*items);
}

//  bool QTableWidget::dropMimeData(int row, int column, const QMimeData
//      *data, Qt::DropAction action)
extern "C" Q_DECL_EXPORT
bool ritual_ZN12QTableWidget12dropMimeDataEiiPK9QMimeDataN2Qt10DropActionE(
    QTableWidget *self,
    int row,
    int column,
    const QMimeData *data,
    Qt::DropAction action) {
  return self->dropMimeData(row, column, data, action);
}

//  Qt::DropActions QTableWidget::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK12QTableWidget20supportedDropActionsEv(
    const QTableWidget *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}

#if QT_CONFIG(draganddrop)
//  void QTableWidget::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget9dropEventEP10QDropEvent(
    QTableWidget *self,
    QDropEvent *event) {
  self->dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  void QTableWidget::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN12QTableWidget8setModelEP18QAbstractItemModel(
    QTableWidget *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  QTableWidgetPrivate *QTableWidget::d_func()
extern "C" Q_DECL_EXPORT
QTableWidgetPrivate *ritual_ZN12QTableWidget6d_funcEv(QTableWidget *self) {
  return self->d_func();
}

//  const QTableWidgetPrivate *QTableWidget::d_func() const
extern "C" Q_DECL_EXPORT
const QTableWidgetPrivate *ritual_ZNK12QTableWidget6d_funcEv(
    const QTableWidget *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQTableWidget, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QTableWidget(
    QTableWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQTableWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QTableWidget, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QTableWidget() {
  return &QTableWidget::staticMetaObject;
}

//  bool QTableWidget::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QTableWidget5eventEP6QEvent(
    QTableWidget *self,
    QEvent *e) {
  return static_cast<OwnQTableWidget *>(self)->OwnQTableWidget::event(e);
}

//  bool QTableWidget::dropMimeData(int row, int column, const QMimeData
//      *data, Qt::DropAction action)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN12QTableWidget12dropMimeDataEiiPK9QMimeDataN2Qt10DropActionE(
    QTableWidget *self,
    int row,
    int column,
    const QMimeData *data,
    Qt::DropAction action) {
  return static_cast<OwnQTableWidget *>(self)->OwnQTableWidget::dropMimeData(
      row,
      column,
      data,
      action);
}

//  Qt::DropActions QTableWidget::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK12QTableWidget20supportedDropActionsEv(
    const QTableWidget *self) {
  return static_cast<int>(
      static_cast<const OwnQTableWidget *>(self)->OwnQTableWidget::supportedDropActions().toInt());
}

#if QT_CONFIG(draganddrop)
//  void QTableWidget::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QTableWidget9dropEventEP10QDropEvent(
    QTableWidget *self,
    QDropEvent *event) {
  static_cast<OwnQTableWidget *>(self)->OwnQTableWidget::dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  void QTableWidget::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN12QTableWidget8setModelEP18QAbstractItemModel(
    QTableWidget *self,
    QAbstractItemModel *model) {
  self->QTableWidget::setModel(model);
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(tablewidget)
#if QT_CONFIG(tablewidget)

//  QStringList QTableWidget::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK12QTableWidget9mimeTypesEv(
    const QTableWidget *self) {
  return new QList<QString>(
      static_cast<const OwnQTableWidget *>(self)->OwnQTableWidget::mimeTypes());
}

//  QMimeData *QTableWidget::mimeData(const QList<QTableWidgetItem *> &items)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK12QTableWidget8mimeDataERK5QListIP16QTableWidgetItemE(
    const QTableWidget *self,
    const QList<QTableWidgetItem *> *items) {
  return static_cast<const OwnQTableWidget *>(self)->OwnQTableWidget::mimeData(
      *items);
}

#endif  // QT_CONFIG(tablewidget)
#endif  // QT_CONFIG(tablewidget)
