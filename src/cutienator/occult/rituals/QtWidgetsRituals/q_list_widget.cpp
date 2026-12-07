//  Written by dev_tooling.RitualGenerator from the records of
//  QtWidgets/qlistwidget.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#include <QtWidgets/qtwidgetsglobal.h>
#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#include <QtWidgets/qlistwidget.h>
#include <QtCore/qstring.h>
#include <QtCore/qpoint.h>
#include <QtCore/qrect.h>
#if QT_CONFIG(itemmodel)
#include <QtCore/qabstractitemmodel.h>
#endif
#if QT_CONFIG(itemmodel)
#include <QtCore/qitemselectionmodel.h>
#endif
#include <QtGui/qregion.h>
#include <QtCore/qsize.h>
#include <QtCore/qvariant.h>
#include <QtCore/qmetaobject.h>
#include <QtCore/qlist.h>
#include <cstring>

//  Only a class built on QListWidget may call these functions of it.
//  This one is, and makes them free for the rituals to call.
struct OwnQListWidget : QListWidget {
  using QListWidget::dropEvent;
  using QListWidget::event;
  using QListWidget::mimeTypes;
  using QListWidget::mimeData;
  using QListWidget::dropMimeData;
  using QListWidget::supportedDropActions;
};

//  A QListWidget that Python can take functions over in. Every QListWidget
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listwidget)
typedef void (*CuteQListWidgetCall0)(const void *, QItemSelectionModel *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listwidget)
typedef void (*CuteQListWidgetCall1)(const void *, QDropEvent *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(draganddrop)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listwidget)
typedef bool (*CuteQListWidgetCall2)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listwidget)
typedef const QList<QString> * (*CuteQListWidgetCall3)(const void *, int *);
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
typedef void * (*CuteQListWidgetCall4)(const void *, const QList<QListWidgetItem *> *, int *);
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
typedef bool (*CuteQListWidgetCall5)(const void *, int, const QMimeData *, int, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
typedef int (*CuteQListWidgetCall6)(const void *, int *);
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listwidget)
typedef void (*CuteQListWidgetCall7)(const void *, QAbstractItemModel *, int *);
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QRect * (*CuteQListWidgetCall8)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall9)(const void *, const QModelIndex *, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QModelIndex * (*CuteQListWidgetCall10)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall11)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall12)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall13)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall14)(const void *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall15)(const void *, const QModelIndex *, const QModelIndex *, const QList<int> *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall16)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall17)(const void *, const QModelIndex *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall18)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall19)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall20)(const void *, QWheelEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall21)(const void *, QTimerEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall22)(const void *, QResizeEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall23)(const void *, QDragMoveEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall24)(const void *, QDragLeaveEvent *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall25)(const void *, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall26)(const void *, QStyleOptionViewItem *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall27)(const void *, QPaintEvent *, int *);
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef int (*CuteQListWidgetCall28)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef int (*CuteQListWidgetCall29)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QModelIndex * (*CuteQListWidgetCall30)(const void *, int, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall31)(const void *, const QRect *, int, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QRegion * (*CuteQListWidgetCall32)(const void *, const QItemSelection *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef const QList<QModelIndex> * (*CuteQListWidgetCall33)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall34)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef bool (*CuteQListWidgetCall35)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall36)(const void *, const QItemSelection *, const QItemSelection *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
typedef void (*CuteQListWidgetCall37)(const void *, const QModelIndex *, const QModelIndex *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
typedef const QSize * (*CuteQListWidgetCall38)(const void *, int *);
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall39)(const void *, const QString *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQListWidgetCall40)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQListWidgetCall41)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void * (*CuteQListWidgetCall42)(const void *, const QModelIndex *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef const QVariant * (*CuteQListWidgetCall43)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall44)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall45)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall46)(const void *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall47)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall48)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall49)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall50)(const void *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall51)(const void *, QWidget *, int, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall52)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall53)(const void *, QObject *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListWidgetCall54)(const void *, const QModelIndex *, int, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef int (*CuteQListWidgetCall55)(const void *, const QModelIndex *, const QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListWidgetCall56)(const void *, bool, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListWidgetCall57)(const void *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall58)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall59)(const void *, QMouseEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall60)(const void *, QDragEnterEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall61)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall62)(const void *, QFocusEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall63)(const void *, QKeyEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
typedef void (*CuteQListWidgetCall64)(const void *, QInputMethodEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
typedef bool (*CuteQListWidgetCall65)(const void *, QObject *, QEvent *, int *);
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQListWidgetCall66)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef const QSize * (*CuteQListWidgetCall67)(const void *, int *);
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQListWidgetCall68)(const void *, QWidget *, int *);
#endif  // QT_CONFIG(scrollarea)
#if !defined(QT_NO_CONTEXTMENU)
#if QT_CONFIG(scrollarea)
typedef void (*CuteQListWidgetCall69)(const void *, QContextMenuEvent *, int *);
#endif  // QT_CONFIG(scrollarea)
#endif  // !defined(QT_NO_CONTEXTMENU)
typedef void (*CuteQListWidgetCall70)(const void *, QEvent *, int *);
typedef void (*CuteQListWidgetCall71)(const void *, QStyleOptionFrame *, int *);
typedef int (*CuteQListWidgetCall72)(const void *, int *);
typedef void (*CuteQListWidgetCall73)(const void *, bool, int *);
typedef int (*CuteQListWidgetCall74)(const void *, int, int *);
typedef bool (*CuteQListWidgetCall75)(const void *, int *);
typedef void * (*CuteQListWidgetCall76)(const void *, int *);
typedef void (*CuteQListWidgetCall77)(const void *, QKeyEvent *, int *);
typedef void (*CuteQListWidgetCall78)(const void *, QEnterEvent *, int *);
typedef void (*CuteQListWidgetCall79)(const void *, QEvent *, int *);
typedef void (*CuteQListWidgetCall80)(const void *, QMoveEvent *, int *);
typedef void (*CuteQListWidgetCall81)(const void *, QCloseEvent *, int *);
#if QT_CONFIG(tabletevent)
typedef void (*CuteQListWidgetCall82)(const void *, QTabletEvent *, int *);
#endif  // QT_CONFIG(tabletevent)
#if !defined(QT_NO_ACTION)
typedef void (*CuteQListWidgetCall83)(const void *, QActionEvent *, int *);
#endif  // !defined(QT_NO_ACTION)
typedef void (*CuteQListWidgetCall84)(const void *, QShowEvent *, int *);
typedef void (*CuteQListWidgetCall85)(const void *, QHideEvent *, int *);
typedef bool (*CuteQListWidgetCall86)(const void *, const QByteArray *, void *, qintptr *, int *);
typedef int (*CuteQListWidgetCall87)(const void *, int, int *);
typedef void (*CuteQListWidgetCall88)(const void *, QPainter *, int *);
typedef void * (*CuteQListWidgetCall89)(const void *, QPoint *, int *);
typedef void * (*CuteQListWidgetCall90)(const void *, int *);
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListWidgetCall91)(const void *, QChildEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListWidgetCall92)(const void *, QEvent *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListWidgetCall93)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
#if !defined(QT_NO_QOBJECT)
typedef void (*CuteQListWidgetCall94)(const void *, const QMetaMethod *, int *);
#endif  // !defined(QT_NO_QOBJECT)
class CuteQListWidget : public QListWidget {
public:
  using QListWidget::QListWidget;
  void *taken[95] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN17QAbstractItemView17setSelectionModelEP19QItemSelectionModel")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN7QWidget9dropEventEP10QDropEvent")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(draganddrop)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN7QObject5eventEP6QEvent")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK11QListWidget9mimeTypesEv")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZNK11QListWidget8mimeDataERK5QListIP15QListWidgetItemE")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZN11QListWidget12dropMimeDataEiPK9QMimeDataN2Qt10DropActionE")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
    if (!std::strcmp(key, "_ZNK11QListWidget20supportedDropActionsEv")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listwidget)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8setModelEP18QAbstractItemModel")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView10visualRectERK11QModelIndex")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView8scrollToERK11QModelIndexNS_10ScrollHintE")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView7indexAtERK6QPoint")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView13doItemsLayoutEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView5resetEv")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setRootIndexERK11QModelIndex")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea16scrollContentsByEii")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11dataChangedERK11QModelIndexS2_RK5QListIiE")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12rowsInsertedERK11QModelIndexii")) {
      taken[16] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView20rowsAboutToBeRemovedERK11QModelIndexii")) {
      taken[17] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget14mouseMoveEventEP11QMouseEvent")) {
      taken[18] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget17mouseReleaseEventEP11QMouseEvent")) {
      taken[19] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(wheelevent)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget10wheelEventEP11QWheelEvent")) {
      taken[20] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(wheelevent)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QObject10timerEventEP11QTimerEvent")) {
      taken[21] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget11resizeEventEP12QResizeEvent")) {
      taken[22] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget13dragMoveEventEP14QDragMoveEvent")) {
      taken[23] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget14dragLeaveEventEP15QDragLeaveEvent")) {
      taken[24] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9startDragE6QFlagsIN2Qt10DropActionEE")) {
      taken[25] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView18initViewItemOptionEP20QStyleOptionViewItem")) {
      taken[26] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN7QWidget10paintEventEP11QPaintEvent")) {
      taken[27] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16horizontalOffsetEv")) {
      taken[28] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14verticalOffsetEv")) {
      taken[29] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10moveCursorENS_12CursorActionE6QFlagsIN2Qt16KeyboardModifierEE")) {
      taken[30] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView12setSelectionERK5QRect6QFlagsIN19QItemSelectionModel13SelectionFlagEE")) {
      taken[31] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView24visualRegionForSelectionERK14QItemSelection")) {
      taken[32] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView15selectedIndexesEv")) {
      taken[33] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateGeometriesEv")) {
      taken[34] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView13isIndexHiddenERK11QModelIndex")) {
      taken[35] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16selectionChangedERK14QItemSelectionS2_")) {
      taken[36] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14currentChangedERK11QModelIndexS2_")) {
      taken[37] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
    if (!std::strcmp(key, "_ZNK19QAbstractScrollArea16viewportSizeHintEv")) {
      taken[38] = call;
      return true;
    }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView14keyboardSearchERK7QString")) {
      taken[39] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView14sizeHintForRowEi")) {
      taken[40] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView17sizeHintForColumnEi")) {
      taken[41] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView20itemDelegateForIndexERK11QModelIndex")) {
      taken[42] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK7QWidget16inputMethodQueryEN2Qt16InputMethodQueryE")) {
      taken[43] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView9selectAllEv")) {
      taken[44] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView16updateEditorDataEv")) {
      taken[45] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView22updateEditorGeometriesEv")) {
      taken[46] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView23verticalScrollbarActionEi")) {
      taken[47] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView25horizontalScrollbarActionEi")) {
      taken[48] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView29verticalScrollbarValueChangedEi")) {
      taken[49] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView31horizontalScrollbarValueChangedEi")) {
      taken[50] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView11closeEditorEP7QWidgetN21QAbstractItemDelegate11EndEditHintE")) {
      taken[51] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView10commitDataEP7QWidget")) {
      taken[52] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView15editorDestroyedEP7QObject")) {
      taken[53] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN17QAbstractItemView4editERK11QModelIndexNS_11EditTriggerEP6QEvent")) {
      taken[54] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZNK17QAbstractItemView16selectionCommandERK11QModelIndexPK6QEvent")) {
      taken[55] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget18focusNextPrevChildEb")) {
      taken[56] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13viewportEventEP6QEvent")) {
      taken[57] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget15mousePressEventEP11QMouseEvent")) {
      taken[58] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget21mouseDoubleClickEventEP11QMouseEvent")) {
      taken[59] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget14dragEnterEventEP15QDragEnterEvent")) {
      taken[60] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // QT_CONFIG(draganddrop)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget12focusInEventEP11QFocusEvent")) {
      taken[61] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13focusOutEventEP11QFocusEvent")) {
      taken[62] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget13keyPressEventEP9QKeyEvent")) {
      taken[63] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QWidget16inputMethodEventEP17QInputMethodEvent")) {
      taken[64] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(itemviews)
    if (!std::strcmp(key, "_ZN7QObject11eventFilterEPS_P6QEvent")) {
      taken[65] = call;
      return true;
    }
#endif  // QT_CONFIG(itemviews)
#endif  // !defined(QT_NO_QOBJECT)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget15minimumSizeHintEv")) {
      taken[66] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZNK7QWidget8sizeHintEv")) {
      taken[67] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
#if QT_CONFIG(scrollarea)
    if (!std::strcmp(key, "_ZN19QAbstractScrollArea13setupViewportEP7QWidget")) {
      taken[68] = call;
      return true;
    }
#endif  // QT_CONFIG(scrollarea)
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

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listwidget)
  //  void QListWidget::setSelectionModel(QItemSelectionModel
  //      *selectionModel)
  void setSelectionModel(QItemSelectionModel *selectionModel) override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQListWidgetCall0 cuteCall = reinterpret_cast<CuteQListWidgetCall0>(taken[0]);
      cuteCall(this, selectionModel, &cuteHandled);
      if (cuteHandled) return;
    }
    QListWidget::setSelectionModel(selectionModel);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listwidget)
  //  void QListWidget::dropEvent(QDropEvent *event)
  void dropEvent(QDropEvent *event) override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQListWidgetCall1 cuteCall = reinterpret_cast<CuteQListWidgetCall1>(taken[1]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QListWidget::dropEvent(event);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(draganddrop)

#if !defined(QT_NO_QOBJECT)
#if QT_CONFIG(listwidget)
  //  bool QListWidget::event(QEvent *e)
  bool event(QEvent *e) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQListWidgetCall2 cuteCall = reinterpret_cast<CuteQListWidgetCall2>(taken[2]);
      bool cuteGiven = cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListWidget::event(e);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // !defined(QT_NO_QOBJECT)

#if QT_CONFIG(listwidget)
  //  QStringList QListWidget::mimeTypes() const
  QStringList mimeTypes() const override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQListWidgetCall3 cuteCall = reinterpret_cast<CuteQListWidgetCall3>(taken[3]);
      const QList<QString> * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListWidget::mimeTypes();
  }
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(listwidget)
  //  QMimeData *QListWidget::mimeData(const QList<QListWidgetItem *>
  //      &items) const
  QMimeData *mimeData(const QList<QListWidgetItem *> &items) const override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQListWidgetCall4 cuteCall = reinterpret_cast<CuteQListWidgetCall4>(taken[4]);
      void * cuteGiven = cuteCall(this, &items, &cuteHandled);
      if (cuteHandled) return static_cast<QMimeData *>(cuteGiven);
    }
    return QListWidget::mimeData(items);
  }
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
  //  bool QListWidget::dropMimeData(int index, const QMimeData *data,
  //      Qt::DropAction action)
  bool dropMimeData(
      int index,
      const QMimeData *data,
      Qt::DropAction action) override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQListWidgetCall5 cuteCall = reinterpret_cast<CuteQListWidgetCall5>(taken[5]);
      bool cuteGiven = cuteCall(this, index, data, static_cast<int>(action), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QListWidget::dropMimeData(index, data, action);
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(listwidget)
#if QT_CONFIG(draganddrop)
  //  Qt::DropActions QListWidget::supportedDropActions() const
  Qt::DropActions supportedDropActions() const override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQListWidgetCall6 cuteCall = reinterpret_cast<CuteQListWidgetCall6>(taken[6]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return QFlags<Qt::DropAction>::fromInt(cuteGiven);
    }
    return QListWidget::supportedDropActions();
  }
#endif  // QT_CONFIG(draganddrop)
#endif  // QT_CONFIG(listwidget)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listwidget)
  //  void QListWidget::setModel(QAbstractItemModel *model)
  void setModel(QAbstractItemModel *model) override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQListWidgetCall7 cuteCall = reinterpret_cast<CuteQListWidgetCall7>(taken[7]);
      cuteCall(this, model, &cuteHandled);
      if (cuteHandled) return;
    }
    QListWidget::setModel(model);
  }
#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(listview)
  //  QRect QListView::visualRect(const QModelIndex &index) const
  QRect visualRect(const QModelIndex &index) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQListWidgetCall8 cuteCall = reinterpret_cast<CuteQListWidgetCall8>(taken[8]);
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
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQListWidgetCall9 cuteCall = reinterpret_cast<CuteQListWidgetCall9>(taken[9]);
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
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQListWidgetCall10 cuteCall = reinterpret_cast<CuteQListWidgetCall10>(taken[10]);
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
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQListWidgetCall11 cuteCall = reinterpret_cast<CuteQListWidgetCall11>(taken[11]);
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
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQListWidgetCall12 cuteCall = reinterpret_cast<CuteQListWidgetCall12>(taken[12]);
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
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQListWidgetCall13 cuteCall = reinterpret_cast<CuteQListWidgetCall13>(taken[13]);
      cuteCall(this, &index, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::setRootIndex(index);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(scrollarea)
#if QT_CONFIG(listview)
  //  void QListView::scrollContentsBy(int dx, int dy)
  void scrollContentsBy(int dx, int dy) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQListWidgetCall14 cuteCall = reinterpret_cast<CuteQListWidgetCall14>(taken[14]);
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
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQListWidgetCall15 cuteCall = reinterpret_cast<CuteQListWidgetCall15>(taken[15]);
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
    if (taken[16]) {
      int cuteHandled = 0;
      CuteQListWidgetCall16 cuteCall = reinterpret_cast<CuteQListWidgetCall16>(taken[16]);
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
    if (taken[17]) {
      int cuteHandled = 0;
      CuteQListWidgetCall17 cuteCall = reinterpret_cast<CuteQListWidgetCall17>(taken[17]);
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
    if (taken[18]) {
      int cuteHandled = 0;
      CuteQListWidgetCall18 cuteCall = reinterpret_cast<CuteQListWidgetCall18>(taken[18]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::mouseMoveEvent(e);
  }
#endif  // QT_CONFIG(listview)

#if QT_CONFIG(listview)
  //  void QListView::mouseReleaseEvent(QMouseEvent *e)
  void mouseReleaseEvent(QMouseEvent *e) override {
    if (taken[19]) {
      int cuteHandled = 0;
      CuteQListWidgetCall19 cuteCall = reinterpret_cast<CuteQListWidgetCall19>(taken[19]);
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
    if (taken[20]) {
      int cuteHandled = 0;
      CuteQListWidgetCall20 cuteCall = reinterpret_cast<CuteQListWidgetCall20>(taken[20]);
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
    if (taken[21]) {
      int cuteHandled = 0;
      CuteQListWidgetCall21 cuteCall = reinterpret_cast<CuteQListWidgetCall21>(taken[21]);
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
    if (taken[22]) {
      int cuteHandled = 0;
      CuteQListWidgetCall22 cuteCall = reinterpret_cast<CuteQListWidgetCall22>(taken[22]);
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
    if (taken[23]) {
      int cuteHandled = 0;
      CuteQListWidgetCall23 cuteCall = reinterpret_cast<CuteQListWidgetCall23>(taken[23]);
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
    if (taken[24]) {
      int cuteHandled = 0;
      CuteQListWidgetCall24 cuteCall = reinterpret_cast<CuteQListWidgetCall24>(taken[24]);
      cuteCall(this, e, &cuteHandled);
      if (cuteHandled) return;
    }
    QListView::dragLeaveEvent(e);
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(itemviews)
#if QT_CONFIG(draganddrop)
#if QT_CONFIG(listview)
  //  void QListView::startDrag(Qt::DropActions supportedActions)
  void startDrag(Qt::DropActions supportedActions) override {
    if (taken[25]) {
      int cuteHandled = 0;
      CuteQListWidgetCall25 cuteCall = reinterpret_cast<CuteQListWidgetCall25>(taken[25]);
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
    if (taken[26]) {
      int cuteHandled = 0;
      CuteQListWidgetCall26 cuteCall = reinterpret_cast<CuteQListWidgetCall26>(taken[26]);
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
    if (taken[27]) {
      int cuteHandled = 0;
      CuteQListWidgetCall27 cuteCall = reinterpret_cast<CuteQListWidgetCall27>(taken[27]);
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
    if (taken[28]) {
      int cuteHandled = 0;
      CuteQListWidgetCall28 cuteCall = reinterpret_cast<CuteQListWidgetCall28>(taken[28]);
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
    if (taken[29]) {
      int cuteHandled = 0;
      CuteQListWidgetCall29 cuteCall = reinterpret_cast<CuteQListWidgetCall29>(taken[29]);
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
    if (taken[30]) {
      int cuteHandled = 0;
      CuteQListWidgetCall30 cuteCall = reinterpret_cast<CuteQListWidgetCall30>(taken[30]);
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
    if (taken[31]) {
      int cuteHandled = 0;
      CuteQListWidgetCall31 cuteCall = reinterpret_cast<CuteQListWidgetCall31>(taken[31]);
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
    if (taken[32]) {
      int cuteHandled = 0;
      CuteQListWidgetCall32 cuteCall = reinterpret_cast<CuteQListWidgetCall32>(taken[32]);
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
    if (taken[33]) {
      int cuteHandled = 0;
      CuteQListWidgetCall33 cuteCall = reinterpret_cast<CuteQListWidgetCall33>(taken[33]);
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
    if (taken[34]) {
      int cuteHandled = 0;
      CuteQListWidgetCall34 cuteCall = reinterpret_cast<CuteQListWidgetCall34>(taken[34]);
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
    if (taken[35]) {
      int cuteHandled = 0;
      CuteQListWidgetCall35 cuteCall = reinterpret_cast<CuteQListWidgetCall35>(taken[35]);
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
    if (taken[36]) {
      int cuteHandled = 0;
      CuteQListWidgetCall36 cuteCall = reinterpret_cast<CuteQListWidgetCall36>(taken[36]);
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
    if (taken[37]) {
      int cuteHandled = 0;
      CuteQListWidgetCall37 cuteCall = reinterpret_cast<CuteQListWidgetCall37>(taken[37]);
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
    if (taken[38]) {
      int cuteHandled = 0;
      CuteQListWidgetCall38 cuteCall = reinterpret_cast<CuteQListWidgetCall38>(taken[38]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QListView::viewportSizeHint();
  }
#endif  // QT_CONFIG(listview)
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::keyboardSearch(const QString &search)
  void keyboardSearch(const QString &search) override {
    if (taken[39]) {
      int cuteHandled = 0;
      CuteQListWidgetCall39 cuteCall = reinterpret_cast<CuteQListWidgetCall39>(taken[39]);
      cuteCall(this, &search, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::keyboardSearch(search);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  int QAbstractItemView::sizeHintForRow(int row) const
  int sizeHintForRow(int row) const override {
    if (taken[40]) {
      int cuteHandled = 0;
      CuteQListWidgetCall40 cuteCall = reinterpret_cast<CuteQListWidgetCall40>(taken[40]);
      int cuteGiven = cuteCall(this, row, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QAbstractItemView::sizeHintForRow(row);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  int QAbstractItemView::sizeHintForColumn(int column) const
  int sizeHintForColumn(int column) const override {
    if (taken[41]) {
      int cuteHandled = 0;
      CuteQListWidgetCall41 cuteCall = reinterpret_cast<CuteQListWidgetCall41>(taken[41]);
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
    if (taken[42]) {
      int cuteHandled = 0;
      CuteQListWidgetCall42 cuteCall = reinterpret_cast<CuteQListWidgetCall42>(taken[42]);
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
    if (taken[43]) {
      int cuteHandled = 0;
      CuteQListWidgetCall43 cuteCall = reinterpret_cast<CuteQListWidgetCall43>(taken[43]);
      const QVariant * cuteGiven = cuteCall(this, static_cast<int>(query), &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractItemView::inputMethodQuery(query);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::selectAll()
  void selectAll() override {
    if (taken[44]) {
      int cuteHandled = 0;
      CuteQListWidgetCall44 cuteCall = reinterpret_cast<CuteQListWidgetCall44>(taken[44]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::selectAll();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorData()
  void updateEditorData() override {
    if (taken[45]) {
      int cuteHandled = 0;
      CuteQListWidgetCall45 cuteCall = reinterpret_cast<CuteQListWidgetCall45>(taken[45]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorData();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::updateEditorGeometries()
  void updateEditorGeometries() override {
    if (taken[46]) {
      int cuteHandled = 0;
      CuteQListWidgetCall46 cuteCall = reinterpret_cast<CuteQListWidgetCall46>(taken[46]);
      cuteCall(this, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::updateEditorGeometries();
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::verticalScrollbarAction(int action)
  void verticalScrollbarAction(int action) override {
    if (taken[47]) {
      int cuteHandled = 0;
      CuteQListWidgetCall47 cuteCall = reinterpret_cast<CuteQListWidgetCall47>(taken[47]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::verticalScrollbarAction(action);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::horizontalScrollbarAction(int action)
  void horizontalScrollbarAction(int action) override {
    if (taken[48]) {
      int cuteHandled = 0;
      CuteQListWidgetCall48 cuteCall = reinterpret_cast<CuteQListWidgetCall48>(taken[48]);
      cuteCall(this, action, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::horizontalScrollbarAction(action);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::verticalScrollbarValueChanged(int value)
  void verticalScrollbarValueChanged(int value) override {
    if (taken[49]) {
      int cuteHandled = 0;
      CuteQListWidgetCall49 cuteCall = reinterpret_cast<CuteQListWidgetCall49>(taken[49]);
      cuteCall(this, value, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::verticalScrollbarValueChanged(value);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::horizontalScrollbarValueChanged(int value)
  void horizontalScrollbarValueChanged(int value) override {
    if (taken[50]) {
      int cuteHandled = 0;
      CuteQListWidgetCall50 cuteCall = reinterpret_cast<CuteQListWidgetCall50>(taken[50]);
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
    if (taken[51]) {
      int cuteHandled = 0;
      CuteQListWidgetCall51 cuteCall = reinterpret_cast<CuteQListWidgetCall51>(taken[51]);
      cuteCall(this, editor, static_cast<int>(hint), &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::closeEditor(editor, hint);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::commitData(QWidget *editor)
  void commitData(QWidget *editor) override {
    if (taken[52]) {
      int cuteHandled = 0;
      CuteQListWidgetCall52 cuteCall = reinterpret_cast<CuteQListWidgetCall52>(taken[52]);
      cuteCall(this, editor, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::commitData(editor);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::editorDestroyed(QObject *editor)
  void editorDestroyed(QObject *editor) override {
    if (taken[53]) {
      int cuteHandled = 0;
      CuteQListWidgetCall53 cuteCall = reinterpret_cast<CuteQListWidgetCall53>(taken[53]);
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
    if (taken[54]) {
      int cuteHandled = 0;
      CuteQListWidgetCall54 cuteCall = reinterpret_cast<CuteQListWidgetCall54>(taken[54]);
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
    if (taken[55]) {
      int cuteHandled = 0;
      CuteQListWidgetCall55 cuteCall = reinterpret_cast<CuteQListWidgetCall55>(taken[55]);
      int cuteGiven = cuteCall(this, &index, event, &cuteHandled);
      if (cuteHandled) return QFlags<QItemSelectionModel::SelectionFlag>::fromInt(cuteGiven);
    }
    return QAbstractItemView::selectionCommand(index, event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  bool QAbstractItemView::focusNextPrevChild(bool next)
  bool focusNextPrevChild(bool next) override {
    if (taken[56]) {
      int cuteHandled = 0;
      CuteQListWidgetCall56 cuteCall = reinterpret_cast<CuteQListWidgetCall56>(taken[56]);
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
    if (taken[57]) {
      int cuteHandled = 0;
      CuteQListWidgetCall57 cuteCall = reinterpret_cast<CuteQListWidgetCall57>(taken[57]);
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
    if (taken[58]) {
      int cuteHandled = 0;
      CuteQListWidgetCall58 cuteCall = reinterpret_cast<CuteQListWidgetCall58>(taken[58]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::mousePressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::mouseDoubleClickEvent(QMouseEvent *event)
  void mouseDoubleClickEvent(QMouseEvent *event) override {
    if (taken[59]) {
      int cuteHandled = 0;
      CuteQListWidgetCall59 cuteCall = reinterpret_cast<CuteQListWidgetCall59>(taken[59]);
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
    if (taken[60]) {
      int cuteHandled = 0;
      CuteQListWidgetCall60 cuteCall = reinterpret_cast<CuteQListWidgetCall60>(taken[60]);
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
    if (taken[61]) {
      int cuteHandled = 0;
      CuteQListWidgetCall61 cuteCall = reinterpret_cast<CuteQListWidgetCall61>(taken[61]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusInEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::focusOutEvent(QFocusEvent *event)
  void focusOutEvent(QFocusEvent *event) override {
    if (taken[62]) {
      int cuteHandled = 0;
      CuteQListWidgetCall62 cuteCall = reinterpret_cast<CuteQListWidgetCall62>(taken[62]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::focusOutEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::keyPressEvent(QKeyEvent *event)
  void keyPressEvent(QKeyEvent *event) override {
    if (taken[63]) {
      int cuteHandled = 0;
      CuteQListWidgetCall63 cuteCall = reinterpret_cast<CuteQListWidgetCall63>(taken[63]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QAbstractItemView::keyPressEvent(event);
  }
#endif  // QT_CONFIG(itemviews)

#if QT_CONFIG(itemviews)
  //  void QAbstractItemView::inputMethodEvent(QInputMethodEvent *event)
  void inputMethodEvent(QInputMethodEvent *event) override {
    if (taken[64]) {
      int cuteHandled = 0;
      CuteQListWidgetCall64 cuteCall = reinterpret_cast<CuteQListWidgetCall64>(taken[64]);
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
    if (taken[65]) {
      int cuteHandled = 0;
      CuteQListWidgetCall65 cuteCall = reinterpret_cast<CuteQListWidgetCall65>(taken[65]);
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
    if (taken[66]) {
      int cuteHandled = 0;
      CuteQListWidgetCall66 cuteCall = reinterpret_cast<CuteQListWidgetCall66>(taken[66]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::minimumSizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  QSize QAbstractScrollArea::sizeHint() const
  QSize sizeHint() const override {
    if (taken[67]) {
      int cuteHandled = 0;
      CuteQListWidgetCall67 cuteCall = reinterpret_cast<CuteQListWidgetCall67>(taken[67]);
      const QSize * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QAbstractScrollArea::sizeHint();
  }
#endif  // QT_CONFIG(scrollarea)

#if QT_CONFIG(scrollarea)
  //  void QAbstractScrollArea::setupViewport(QWidget *viewport)
  void setupViewport(QWidget *viewport) override {
    if (taken[68]) {
      int cuteHandled = 0;
      CuteQListWidgetCall68 cuteCall = reinterpret_cast<CuteQListWidgetCall68>(taken[68]);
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
    if (taken[69]) {
      int cuteHandled = 0;
      CuteQListWidgetCall69 cuteCall = reinterpret_cast<CuteQListWidgetCall69>(taken[69]);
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
      CuteQListWidgetCall70 cuteCall = reinterpret_cast<CuteQListWidgetCall70>(taken[70]);
      cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::changeEvent(a0);
  }

  //  void QFrame::initStyleOption(QStyleOptionFrame *option) const
  void initStyleOption(QStyleOptionFrame *option) const override {
    if (taken[71]) {
      int cuteHandled = 0;
      CuteQListWidgetCall71 cuteCall = reinterpret_cast<CuteQListWidgetCall71>(taken[71]);
      cuteCall(this, option, &cuteHandled);
      if (cuteHandled) return;
    }
    QFrame::initStyleOption(option);
  }

  //  int QWidget::devType() const
  int devType() const override {
    if (taken[72]) {
      int cuteHandled = 0;
      CuteQListWidgetCall72 cuteCall = reinterpret_cast<CuteQListWidgetCall72>(taken[72]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::devType();
  }

  //  void QWidget::setVisible(bool visible)
  void setVisible(bool visible) override {
    if (taken[73]) {
      int cuteHandled = 0;
      CuteQListWidgetCall73 cuteCall = reinterpret_cast<CuteQListWidgetCall73>(taken[73]);
      cuteCall(this, visible, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::setVisible(visible);
  }

  //  int QWidget::heightForWidth(int a0) const
  int heightForWidth(int a0) const override {
    if (taken[74]) {
      int cuteHandled = 0;
      CuteQListWidgetCall74 cuteCall = reinterpret_cast<CuteQListWidgetCall74>(taken[74]);
      int cuteGiven = cuteCall(this, a0, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::heightForWidth(a0);
  }

  //  bool QWidget::hasHeightForWidth() const
  bool hasHeightForWidth() const override {
    if (taken[75]) {
      int cuteHandled = 0;
      CuteQListWidgetCall75 cuteCall = reinterpret_cast<CuteQListWidgetCall75>(taken[75]);
      bool cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::hasHeightForWidth();
  }

  //  QPaintEngine *QWidget::paintEngine() const
  QPaintEngine *paintEngine() const override {
    if (taken[76]) {
      int cuteHandled = 0;
      CuteQListWidgetCall76 cuteCall = reinterpret_cast<CuteQListWidgetCall76>(taken[76]);
      void * cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintEngine *>(cuteGiven);
    }
    return QWidget::paintEngine();
  }

  //  void QWidget::keyReleaseEvent(QKeyEvent *event)
  void keyReleaseEvent(QKeyEvent *event) override {
    if (taken[77]) {
      int cuteHandled = 0;
      CuteQListWidgetCall77 cuteCall = reinterpret_cast<CuteQListWidgetCall77>(taken[77]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::keyReleaseEvent(event);
  }

  //  void QWidget::enterEvent(QEnterEvent *event)
  void enterEvent(QEnterEvent *event) override {
    if (taken[78]) {
      int cuteHandled = 0;
      CuteQListWidgetCall78 cuteCall = reinterpret_cast<CuteQListWidgetCall78>(taken[78]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::enterEvent(event);
  }

  //  void QWidget::leaveEvent(QEvent *event)
  void leaveEvent(QEvent *event) override {
    if (taken[79]) {
      int cuteHandled = 0;
      CuteQListWidgetCall79 cuteCall = reinterpret_cast<CuteQListWidgetCall79>(taken[79]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::leaveEvent(event);
  }

  //  void QWidget::moveEvent(QMoveEvent *event)
  void moveEvent(QMoveEvent *event) override {
    if (taken[80]) {
      int cuteHandled = 0;
      CuteQListWidgetCall80 cuteCall = reinterpret_cast<CuteQListWidgetCall80>(taken[80]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::moveEvent(event);
  }

  //  void QWidget::closeEvent(QCloseEvent *event)
  void closeEvent(QCloseEvent *event) override {
    if (taken[81]) {
      int cuteHandled = 0;
      CuteQListWidgetCall81 cuteCall = reinterpret_cast<CuteQListWidgetCall81>(taken[81]);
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
      CuteQListWidgetCall82 cuteCall = reinterpret_cast<CuteQListWidgetCall82>(taken[82]);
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
      CuteQListWidgetCall83 cuteCall = reinterpret_cast<CuteQListWidgetCall83>(taken[83]);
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
      CuteQListWidgetCall84 cuteCall = reinterpret_cast<CuteQListWidgetCall84>(taken[84]);
      cuteCall(this, event, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::showEvent(event);
  }

  //  void QWidget::hideEvent(QHideEvent *event)
  void hideEvent(QHideEvent *event) override {
    if (taken[85]) {
      int cuteHandled = 0;
      CuteQListWidgetCall85 cuteCall = reinterpret_cast<CuteQListWidgetCall85>(taken[85]);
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
      CuteQListWidgetCall86 cuteCall = reinterpret_cast<CuteQListWidgetCall86>(taken[86]);
      bool cuteGiven = cuteCall(this, &eventType, message, result, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::nativeEvent(eventType, message, result);
  }

  //  int QWidget::metric(PaintDeviceMetric a0) const
  int metric(QPaintDevice::PaintDeviceMetric a0) const override {
    if (taken[87]) {
      int cuteHandled = 0;
      CuteQListWidgetCall87 cuteCall = reinterpret_cast<CuteQListWidgetCall87>(taken[87]);
      int cuteGiven = cuteCall(this, static_cast<int>(a0), &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return QWidget::metric(a0);
  }

  //  void QWidget::initPainter(QPainter *painter) const
  void initPainter(QPainter *painter) const override {
    if (taken[88]) {
      int cuteHandled = 0;
      CuteQListWidgetCall88 cuteCall = reinterpret_cast<CuteQListWidgetCall88>(taken[88]);
      cuteCall(this, painter, &cuteHandled);
      if (cuteHandled) return;
    }
    QWidget::initPainter(painter);
  }

  //  QPaintDevice *QWidget::redirected(QPoint *offset) const
  QPaintDevice *redirected(QPoint *offset) const override {
    if (taken[89]) {
      int cuteHandled = 0;
      CuteQListWidgetCall89 cuteCall = reinterpret_cast<CuteQListWidgetCall89>(taken[89]);
      void * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled) return static_cast<QPaintDevice *>(cuteGiven);
    }
    return QWidget::redirected(offset);
  }

  //  QPainter *QWidget::sharedPainter() const
  QPainter *sharedPainter() const override {
    if (taken[90]) {
      int cuteHandled = 0;
      CuteQListWidgetCall90 cuteCall = reinterpret_cast<CuteQListWidgetCall90>(taken[90]);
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
      CuteQListWidgetCall91 cuteCall = reinterpret_cast<CuteQListWidgetCall91>(taken[91]);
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
      CuteQListWidgetCall92 cuteCall = reinterpret_cast<CuteQListWidgetCall92>(taken[92]);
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
      CuteQListWidgetCall93 cuteCall = reinterpret_cast<CuteQListWidgetCall93>(taken[93]);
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
      CuteQListWidgetCall94 cuteCall = reinterpret_cast<CuteQListWidgetCall94>(taken[94]);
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
    return cuteClassMeta ? cuteClassMeta : QListWidget::metaObject();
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
    return QListWidget::qt_metacall(cuteKind, cuteIndex, cuteArguments);
  }
};

//  const QMetaObject *QListWidget::metaObject() const
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_ZNK11QListWidget10metaObjectEv(
    const QListWidget *self) {
  return self->metaObject();
}

//  void *QListWidget::qt_metacast(const char *a0)
extern "C" Q_DECL_EXPORT
void *ritual_ZN11QListWidget11qt_metacastEPKc(
    QListWidget *self,
    const char *a0) {
  return self->qt_metacast(a0);
}

//  int QListWidget::qt_metacall(QMetaObject::Call a0, int a1, void **a2)
extern "C" Q_DECL_EXPORT
int ritual_ZN11QListWidget11qt_metacallEN11QMetaObject4CallEiPPv(
    QListWidget *self,
    QMetaObject::Call a0,
    int a1,
    void **a2) {
  return self->qt_metacall(a0, a1, a2);
}

//  QString QListWidget::tr(const char *s, const char *c, int n)
extern "C" Q_DECL_EXPORT
QString *ritual_ZN11QListWidget2trEPKcS1_i(
    const char *s,
    const char *c,
    int n) {
  return new QString(QListWidget::tr(s, c, n));
}

//  QListWidget::QListWidget(QWidget *parent)
extern "C" Q_DECL_EXPORT
QListWidget *ritual_ZN11QListWidgetC1EP7QWidget(QWidget *parent) {
  return new CuteQListWidget(parent);
}

//  QListWidget::~QListWidget()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidgetD1Ev(QListWidget *self) {
  delete self;
}

//  void QListWidget::setSelectionModel(QItemSelectionModel *selectionModel)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget17setSelectionModelEP19QItemSelectionModel(
    QListWidget *self,
    QItemSelectionModel *selectionModel) {
  self->setSelectionModel(selectionModel);
}

//  QListWidgetItem *QListWidget::item(int row) const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK11QListWidget4itemEi(
    const QListWidget *self,
    int row) {
  return self->item(row);
}

//  int QListWidget::row(const QListWidgetItem *item) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QListWidget3rowEPK15QListWidgetItem(
    const QListWidget *self,
    const QListWidgetItem *item) {
  return self->row(item);
}

//  void QListWidget::insertItem(int row, QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget10insertItemEiP15QListWidgetItem(
    QListWidget *self,
    int row,
    QListWidgetItem *item) {
  self->insertItem(row, item);
}

//  void QListWidget::insertItem(int row, const QString &label)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget10insertItemEiRK7QString(
    QListWidget *self,
    int row,
    const QString *label) {
  self->insertItem(row, *label);
}

//  void QListWidget::insertItems(int row, const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget11insertItemsEiRK5QListI7QStringE(
    QListWidget *self,
    int row,
    const QList<QString> *labels) {
  self->insertItems(row, *labels);
}

//  void QListWidget::addItem(const QString &label)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget7addItemERK7QString(
    QListWidget *self,
    const QString *label) {
  self->addItem(*label);
}

//  void QListWidget::addItem(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget7addItemEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->addItem(item);
}

//  void QListWidget::addItems(const QStringList &labels)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget8addItemsERK5QListI7QStringE(
    QListWidget *self,
    const QList<QString> *labels) {
  self->addItems(*labels);
}

//  QListWidgetItem *QListWidget::takeItem(int row)
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZN11QListWidget8takeItemEi(
    QListWidget *self,
    int row) {
  return self->takeItem(row);
}

//  int QListWidget::count() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QListWidget5countEv(const QListWidget *self) {
  return self->count();
}

//  QListWidgetItem *QListWidget::currentItem() const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK11QListWidget11currentItemEv(
    const QListWidget *self) {
  return self->currentItem();
}

//  void QListWidget::setCurrentItem(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget14setCurrentItemEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->setCurrentItem(item);
}

//  void QListWidget::setCurrentItem(QListWidgetItem *item,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget14setCurrentItemEP15QListWidgetItem6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QListWidget *self,
    QListWidgetItem *item,
    int command) {
  self->setCurrentItem(
      item,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  int QListWidget::currentRow() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QListWidget10currentRowEv(const QListWidget *self) {
  return self->currentRow();
}

//  void QListWidget::setCurrentRow(int row)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget13setCurrentRowEi(QListWidget *self, int row) {
  self->setCurrentRow(row);
}

//  void QListWidget::setCurrentRow(int row,
//      QItemSelectionModel::SelectionFlags command)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget13setCurrentRowEi6QFlagsIN19QItemSelectionModel13SelectionFlagEE(
    QListWidget *self,
    int row,
    int command) {
  self->setCurrentRow(
      row,
      QFlags<QItemSelectionModel::SelectionFlag>::fromInt(command));
}

//  QListWidgetItem *QListWidget::itemAt(const QPoint &p) const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK11QListWidget6itemAtERK6QPoint(
    const QListWidget *self,
    const QPoint *p) {
  return self->itemAt(*p);
}

//  QListWidgetItem *QListWidget::itemAt(int x, int y) const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK11QListWidget6itemAtEii(
    const QListWidget *self,
    int x,
    int y) {
  return self->itemAt(x, y);
}

//  QRect QListWidget::visualItemRect(const QListWidgetItem *item) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK11QListWidget14visualItemRectEPK15QListWidgetItem(
    const QListWidget *self,
    const QListWidgetItem *item) {
  return new QRect(self->visualItemRect(item));
}

//  void QListWidget::sortItems(Qt::SortOrder order)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget9sortItemsEN2Qt9SortOrderE(
    QListWidget *self,
    Qt::SortOrder order) {
  self->sortItems(order);
}

//  void QListWidget::setSortingEnabled(bool enable)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget17setSortingEnabledEb(
    QListWidget *self,
    bool enable) {
  self->setSortingEnabled(enable);
}

//  bool QListWidget::isSortingEnabled() const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QListWidget16isSortingEnabledEv(const QListWidget *self) {
  return self->isSortingEnabled();
}

//  void QListWidget::editItem(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget8editItemEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->editItem(item);
}

//  void QListWidget::openPersistentEditor(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget20openPersistentEditorEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->openPersistentEditor(item);
}

//  void QListWidget::closePersistentEditor(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget21closePersistentEditorEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->closePersistentEditor(item);
}

//  bool QListWidget::isPersistentEditorOpen(QListWidgetItem *item) const
extern "C" Q_DECL_EXPORT
bool ritual_ZNK11QListWidget22isPersistentEditorOpenEP15QListWidgetItem(
    const QListWidget *self,
    QListWidgetItem *item) {
  return self->isPersistentEditorOpen(item);
}

//  QWidget *QListWidget::itemWidget(QListWidgetItem *item) const
extern "C" Q_DECL_EXPORT
QWidget *ritual_ZNK11QListWidget10itemWidgetEP15QListWidgetItem(
    const QListWidget *self,
    QListWidgetItem *item) {
  return self->itemWidget(item);
}

//  void QListWidget::setItemWidget(QListWidgetItem *item, QWidget *widget)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget13setItemWidgetEP15QListWidgetItemP7QWidget(
    QListWidget *self,
    QListWidgetItem *item,
    QWidget *widget) {
  self->setItemWidget(item, widget);
}

//  void QListWidget::removeItemWidget(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget16removeItemWidgetEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->removeItemWidget(item);
}

//  QList<QListWidgetItem *> QListWidget::selectedItems() const
extern "C" Q_DECL_EXPORT
QList<QListWidgetItem *> *ritual_ZNK11QListWidget13selectedItemsEv(
    const QListWidget *self) {
  return new QList<QListWidgetItem *>(self->selectedItems());
}

//  QList<QListWidgetItem *> QListWidget::findItems(const QString &text,
//      Qt::MatchFlags flags) const
extern "C" Q_DECL_EXPORT
QList<QListWidgetItem *> *ritual_ZNK11QListWidget9findItemsERK7QString6QFlagsIN2Qt9MatchFlagEE(
    const QListWidget *self,
    const QString *text,
    int flags) {
  return new QList<QListWidgetItem *>(
      self->findItems(
          *text,
          QFlags<Qt::MatchFlag>::fromInt(flags)));
}

//  QList<QListWidgetItem *> QListWidget::items(const QMimeData *data) const
extern "C" Q_DECL_EXPORT
QList<QListWidgetItem *> *ritual_ZNK11QListWidget5itemsEPK9QMimeData(
    const QListWidget *self,
    const QMimeData *data) {
  return new QList<QListWidgetItem *>(self->items(data));
}

//  QModelIndex QListWidget::indexFromItem(const QListWidgetItem *item) const
extern "C" Q_DECL_EXPORT
QModelIndex *ritual_ZNK11QListWidget13indexFromItemEPK15QListWidgetItem(
    const QListWidget *self,
    const QListWidgetItem *item) {
  return new QModelIndex(self->indexFromItem(item));
}

//  QListWidgetItem *QListWidget::itemFromIndex(const QModelIndex &index)
//      const
extern "C" Q_DECL_EXPORT
QListWidgetItem *ritual_ZNK11QListWidget13itemFromIndexERK11QModelIndex(
    const QListWidget *self,
    const QModelIndex *index) {
  return self->itemFromIndex(*index);
}

#if QT_CONFIG(draganddrop)
//  void QListWidget::setSupportedDragActions(Qt::DropActions actions)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget23setSupportedDragActionsE6QFlagsIN2Qt10DropActionEE(
    QListWidget *self,
    int actions) {
  self->setSupportedDragActions(QFlags<Qt::DropAction>::fromInt(actions));
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QListWidget::supportedDragActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QListWidget20supportedDragActionsEv(
    const QListWidget *self) {
  return static_cast<int>(self->supportedDragActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  void QListWidget::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget9dropEventEP10QDropEvent(
    QListWidget *self,
    QDropEvent *event) {
  self->dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  void QListWidget::scrollToItem(const QListWidgetItem *item,
//      QAbstractItemView::ScrollHint hint)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget12scrollToItemEPK15QListWidgetItemN17QAbstractItemView10ScrollHintE(
    QListWidget *self,
    const QListWidgetItem *item,
    QAbstractItemView::ScrollHint hint) {
  self->scrollToItem(item, hint);
}

//  void QListWidget::clear()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget5clearEv(QListWidget *self) {
  self->clear();
}

//  void QListWidget::itemPressed(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget11itemPressedEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->itemPressed(item);
}

//  void QListWidget::itemClicked(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget11itemClickedEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->itemClicked(item);
}

//  void QListWidget::itemDoubleClicked(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget17itemDoubleClickedEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->itemDoubleClicked(item);
}

//  void QListWidget::itemActivated(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget13itemActivatedEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->itemActivated(item);
}

//  void QListWidget::itemEntered(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget11itemEnteredEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->itemEntered(item);
}

//  void QListWidget::itemChanged(QListWidgetItem *item)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget11itemChangedEP15QListWidgetItem(
    QListWidget *self,
    QListWidgetItem *item) {
  self->itemChanged(item);
}

//  void QListWidget::currentItemChanged(QListWidgetItem *current,
//      QListWidgetItem *previous)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget18currentItemChangedEP15QListWidgetItemS1_(
    QListWidget *self,
    QListWidgetItem *current,
    QListWidgetItem *previous) {
  self->currentItemChanged(current, previous);
}

//  void QListWidget::currentTextChanged(const QString &currentText)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget18currentTextChangedERK7QString(
    QListWidget *self,
    const QString *currentText) {
  self->currentTextChanged(*currentText);
}

//  void QListWidget::currentRowChanged(int currentRow)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget17currentRowChangedEi(
    QListWidget *self,
    int currentRow) {
  self->currentRowChanged(currentRow);
}

//  void QListWidget::itemSelectionChanged()
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget20itemSelectionChangedEv(QListWidget *self) {
  self->itemSelectionChanged();
}

//  bool QListWidget::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QListWidget5eventEP6QEvent(QListWidget *self, QEvent *e) {
  return self->event(e);
}

//  QStringList QListWidget::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_ZNK11QListWidget9mimeTypesEv(
    const QListWidget *self) {
  return new QList<QString>(self->mimeTypes());
}

//  QMimeData *QListWidget::mimeData(const QList<QListWidgetItem *> &items)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_ZNK11QListWidget8mimeDataERK5QListIP15QListWidgetItemE(
    const QListWidget *self,
    const QList<QListWidgetItem *> *items) {
  return self->mimeData(*items);
}

#if QT_CONFIG(draganddrop)
//  bool QListWidget::dropMimeData(int index, const QMimeData *data,
//      Qt::DropAction action)
extern "C" Q_DECL_EXPORT
bool ritual_ZN11QListWidget12dropMimeDataEiPK9QMimeDataN2Qt10DropActionE(
    QListWidget *self,
    int index,
    const QMimeData *data,
    Qt::DropAction action) {
  return self->dropMimeData(index, data, action);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QListWidget::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK11QListWidget20supportedDropActionsEv(
    const QListWidget *self) {
  return static_cast<int>(self->supportedDropActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

//  void QListWidget::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_ZN11QListWidget8setModelEP18QAbstractItemModel(
    QListWidget *self,
    QAbstractItemModel *model) {
  self->setModel(model);
}

//  Qt::SortOrder QListWidget::sortOrder() const
extern "C" Q_DECL_EXPORT
Qt::SortOrder ritual_ZNK11QListWidget9sortOrderEv(const QListWidget *self) {
  return self->sortOrder();
}

//  QListWidgetPrivate *QListWidget::d_func()
extern "C" Q_DECL_EXPORT
QListWidgetPrivate *ritual_ZN11QListWidget6d_funcEv(QListWidget *self) {
  return self->d_func();
}

//  const QListWidgetPrivate *QListWidget::d_func() const
extern "C" Q_DECL_EXPORT
const QListWidgetPrivate *ritual_ZNK11QListWidget6d_funcEv(
    const QListWidget *self) {
  return self->d_func();
}

//  a Python function taken by a CuteQListWidget, for the function named by
//      the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QListWidget(
    QListWidget *self,
    const char *key,
    void *call) {
  return static_cast<CuteQListWidget *>(self)->take(key, call);
}

//  the method list moc wrote for QListWidget, for the extra method lists of
//      the classes of Python built on it
extern "C" Q_DECL_EXPORT
const QMetaObject *ritual_method_list_QListWidget() {
  return &QListWidget::staticMetaObject;
}

//  void QListWidget::setSelectionModel(QItemSelectionModel *selectionModel)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QListWidget17setSelectionModelEP19QItemSelectionModel(
    QListWidget *self,
    QItemSelectionModel *selectionModel) {
  self->QListWidget::setSelectionModel(selectionModel);
}

#if QT_CONFIG(draganddrop)
//  void QListWidget::dropEvent(QDropEvent *event)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QListWidget9dropEventEP10QDropEvent(
    QListWidget *self,
    QDropEvent *event) {
  static_cast<OwnQListWidget *>(self)->OwnQListWidget::dropEvent(event);
}
#endif  // QT_CONFIG(draganddrop)

//  bool QListWidget::event(QEvent *e)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QListWidget5eventEP6QEvent(
    QListWidget *self,
    QEvent *e) {
  return static_cast<OwnQListWidget *>(self)->OwnQListWidget::event(e);
}

#if QT_CONFIG(draganddrop)
//  bool QListWidget::dropMimeData(int index, const QMimeData *data,
//      Qt::DropAction action)
extern "C" Q_DECL_EXPORT
bool ritual_own_ZN11QListWidget12dropMimeDataEiPK9QMimeDataN2Qt10DropActionE(
    QListWidget *self,
    int index,
    const QMimeData *data,
    Qt::DropAction action) {
  return static_cast<OwnQListWidget *>(self)->OwnQListWidget::dropMimeData(
      index,
      data,
      action);
}
#endif  // QT_CONFIG(draganddrop)

#if QT_CONFIG(draganddrop)
//  Qt::DropActions QListWidget::supportedDropActions() const
extern "C" Q_DECL_EXPORT
int ritual_own_ZNK11QListWidget20supportedDropActionsEv(
    const QListWidget *self) {
  return static_cast<int>(
      static_cast<const OwnQListWidget *>(self)->OwnQListWidget::supportedDropActions().toInt());
}
#endif  // QT_CONFIG(draganddrop)

//  void QListWidget::setModel(QAbstractItemModel *model)
extern "C" Q_DECL_EXPORT
void ritual_own_ZN11QListWidget8setModelEP18QAbstractItemModel(
    QListWidget *self,
    QAbstractItemModel *model) {
  self->QListWidget::setModel(model);
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#if QT_CONFIG(listwidget)
#if QT_CONFIG(listwidget)

//  QStringList QListWidget::mimeTypes() const
extern "C" Q_DECL_EXPORT
QList<QString> *ritual_own_ZNK11QListWidget9mimeTypesEv(
    const QListWidget *self) {
  return new QList<QString>(
      static_cast<const OwnQListWidget *>(self)->OwnQListWidget::mimeTypes());
}

//  QMimeData *QListWidget::mimeData(const QList<QListWidgetItem *> &items)
//      const
extern "C" Q_DECL_EXPORT
QMimeData *ritual_own_ZNK11QListWidget8mimeDataERK5QListIP15QListWidgetItemE(
    const QListWidget *self,
    const QList<QListWidgetItem *> *items) {
  return static_cast<const OwnQListWidget *>(self)->OwnQListWidget::mimeData(
      *items);
}

#endif  // QT_CONFIG(listwidget)
#endif  // QT_CONFIG(listwidget)
