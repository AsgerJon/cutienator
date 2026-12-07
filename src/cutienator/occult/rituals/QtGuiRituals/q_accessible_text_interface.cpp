//  Written by dev_tooling.RitualGenerator from the records of
//  QtGui/qaccessible.h, Qt 6.12.0. Changes made here are lost.
#include <QtGui/qtguiglobal.h>
#if QT_CONFIG(accessibility)
#include <QtGui/qaccessible.h>
#include <QtCore/qstring.h>
#include <QtCore/qrect.h>
#include <QtCore/qpoint.h>
#include <cstring>

//  A QAccessibleTextInterface that Python can take functions over in. Every QAccessibleTextInterface
//  Python makes is one. Each function below asks the Python
//  function handed over for it, and runs Qt's own without one.
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextInterfaceCall0)(const void *, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTextInterfaceCall1)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextInterfaceCall2)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextInterfaceCall3)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextInterfaceCall4)(const void *, int, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTextInterfaceCall5)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextInterfaceCall6)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleTextInterfaceCall7)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleTextInterfaceCall8)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleTextInterfaceCall9)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleTextInterfaceCall10)(const void *, int, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTextInterfaceCall11)(const void *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef const QRect * (*CuteQAccessibleTextInterfaceCall12)(const void *, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef int (*CuteQAccessibleTextInterfaceCall13)(const void *, const QPoint *, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef void (*CuteQAccessibleTextInterfaceCall14)(const void *, int, int, int *);
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
typedef QString * (*CuteQAccessibleTextInterfaceCall15)(const void *, int, int *, int *, int *);
#endif  // QT_CONFIG(accessibility)
class CuteQAccessibleTextInterface : public QAccessibleTextInterface {
public:
  using QAccessibleTextInterface::QAccessibleTextInterface;
  void *taken[16] = {};

  bool take(const char *key, void *call) {
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface9selectionEiPiS0_")) {
      taken[0] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14selectionCountEv")) {
      taken[1] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12addSelectionEii")) {
      taken[2] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface15removeSelectionEi")) {
      taken[3] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface12setSelectionEiii")) {
      taken[4] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14cursorPositionEv")) {
      taken[5] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17setCursorPositionEi")) {
      taken[6] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface4textEii")) {
      taken[7] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface16textBeforeOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[8] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface15textAfterOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[9] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface12textAtOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_")) {
      taken[10] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface14characterCountEv")) {
      taken[11] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13characterRectEi")) {
      taken[12] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface13offsetAtPointERK6QPoint")) {
      taken[13] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZN24QAccessibleTextInterface17scrollToSubstringEii")) {
      taken[14] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
#if QT_CONFIG(accessibility)
    if (!std::strcmp(key, "_ZNK24QAccessibleTextInterface10attributesEiPiS0_")) {
      taken[15] = call;
      return true;
    }
#endif  // QT_CONFIG(accessibility)
    return false;
  }

#if QT_CONFIG(accessibility)
  //  void QAccessibleTextInterface::selection(int selectionIndex, int
  //      *startOffset, int *endOffset) const
  void selection(
      int selectionIndex,
      int *startOffset,
      int *endOffset) const override {
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall0 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall0>(taken[0]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTextInterface::selectionCount() const
  int selectionCount() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall1 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleTextInterface::addSelection(int startOffset, int
  //      endOffset)
  void addSelection(int startOffset, int endOffset) override {
    if (taken[2]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall2 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall2>(taken[2]);
      cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleTextInterface::removeSelection(int selectionIndex)
  void removeSelection(int selectionIndex) override {
    if (taken[3]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall3 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall3>(taken[3]);
      cuteCall(this, selectionIndex, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleTextInterface::setSelection(int selectionIndex, int
  //      startOffset, int endOffset)
  void setSelection(
      int selectionIndex,
      int startOffset,
      int endOffset) override {
    if (taken[4]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall4 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall4>(taken[4]);
      cuteCall(this, selectionIndex, startOffset, endOffset, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTextInterface::cursorPosition() const
  int cursorPosition() const override {
    if (taken[5]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall5 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall5>(taken[5]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleTextInterface::setCursorPosition(int position)
  void setCursorPosition(int position) override {
    if (taken[6]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall6 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall6>(taken[6]);
      cuteCall(this, position, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleTextInterface::text(int startOffset, int
  //      endOffset) const
  QString text(int startOffset, int endOffset) const override {
    if (taken[7]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall7 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall7>(taken[7]);
      QString * cuteGiven = cuteCall(this, startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleTextInterface::textBeforeOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textBeforeOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[8]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall8 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall8>(taken[8]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextInterface::textBeforeOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleTextInterface::textAfterOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textAfterOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[9]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall9 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall9>(taken[9]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextInterface::textAfterOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleTextInterface::textAtOffset(int offset,
  //      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
  //      *endOffset) const
  QString textAtOffset(
      int offset,
      QAccessible::TextBoundaryType boundaryType,
      int *startOffset,
      int *endOffset) const override {
    if (taken[10]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall10 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall10>(taken[10]);
      QString * cuteGiven = cuteCall(this, offset, static_cast<int>(boundaryType), startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QAccessibleTextInterface::textAtOffset(offset, boundaryType, startOffset, endOffset);
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTextInterface::characterCount() const
  int characterCount() const override {
    if (taken[11]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall11 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall11>(taken[11]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QRect QAccessibleTextInterface::characterRect(int offset) const
  QRect characterRect(int offset) const override {
    if (taken[12]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall12 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall12>(taken[12]);
      const QRect * cuteGiven = cuteCall(this, offset, &cuteHandled);
      if (cuteHandled && cuteGiven) return *cuteGiven;
    }
    return QRect();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  int QAccessibleTextInterface::offsetAtPoint(const QPoint &point)
  //      const
  int offsetAtPoint(const QPoint &point) const override {
    if (taken[13]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall13 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall13>(taken[13]);
      int cuteGiven = cuteCall(this, &point, &cuteHandled);
      if (cuteHandled) return cuteGiven;
    }
    return int();
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  void QAccessibleTextInterface::scrollToSubstring(int startIndex, int
  //      endIndex)
  void scrollToSubstring(int startIndex, int endIndex) override {
    if (taken[14]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall14 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall14>(taken[14]);
      cuteCall(this, startIndex, endIndex, &cuteHandled);
      if (cuteHandled) return;
    }
  }
#endif  // QT_CONFIG(accessibility)

#if QT_CONFIG(accessibility)
  //  QString QAccessibleTextInterface::attributes(int offset, int
  //      *startOffset, int *endOffset) const
  QString attributes(
      int offset,
      int *startOffset,
      int *endOffset) const override {
    if (taken[15]) {
      int cuteHandled = 0;
      CuteQAccessibleTextInterfaceCall15 cuteCall = reinterpret_cast<CuteQAccessibleTextInterfaceCall15>(taken[15]);
      QString * cuteGiven = cuteCall(this, offset, startOffset, endOffset, &cuteHandled);
      if (cuteHandled && cuteGiven) {
        QString cuteBack(*cuteGiven);
        delete cuteGiven;
        return cuteBack;
      }
    }
    return QString();
  }
#endif  // QT_CONFIG(accessibility)
};

//  QAccessibleTextInterface::~QAccessibleTextInterface()
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAccessibleTextInterfaceD1Ev(
    QAccessibleTextInterface *self) {
  delete self;
}

//  void QAccessibleTextInterface::selection(int selectionIndex, int
//      *startOffset, int *endOffset) const
extern "C" Q_DECL_EXPORT
void ritual_ZNK24QAccessibleTextInterface9selectionEiPiS0_(
    const QAccessibleTextInterface *self,
    int selectionIndex,
    int *startOffset,
    int *endOffset) {
  self->selection(selectionIndex, startOffset, endOffset);
}

//  int QAccessibleTextInterface::selectionCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QAccessibleTextInterface14selectionCountEv(
    const QAccessibleTextInterface *self) {
  return self->selectionCount();
}

//  void QAccessibleTextInterface::addSelection(int startOffset, int
//      endOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAccessibleTextInterface12addSelectionEii(
    QAccessibleTextInterface *self,
    int startOffset,
    int endOffset) {
  self->addSelection(startOffset, endOffset);
}

//  void QAccessibleTextInterface::removeSelection(int selectionIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAccessibleTextInterface15removeSelectionEi(
    QAccessibleTextInterface *self,
    int selectionIndex) {
  self->removeSelection(selectionIndex);
}

//  void QAccessibleTextInterface::setSelection(int selectionIndex, int
//      startOffset, int endOffset)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAccessibleTextInterface12setSelectionEiii(
    QAccessibleTextInterface *self,
    int selectionIndex,
    int startOffset,
    int endOffset) {
  self->setSelection(selectionIndex, startOffset, endOffset);
}

//  int QAccessibleTextInterface::cursorPosition() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QAccessibleTextInterface14cursorPositionEv(
    const QAccessibleTextInterface *self) {
  return self->cursorPosition();
}

//  void QAccessibleTextInterface::setCursorPosition(int position)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAccessibleTextInterface17setCursorPositionEi(
    QAccessibleTextInterface *self,
    int position) {
  self->setCursorPosition(position);
}

//  QString QAccessibleTextInterface::text(int startOffset, int endOffset)
//      const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QAccessibleTextInterface4textEii(
    const QAccessibleTextInterface *self,
    int startOffset,
    int endOffset) {
  return new QString(self->text(startOffset, endOffset));
}

//  QString QAccessibleTextInterface::textBeforeOffset(int offset,
//      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
//      *endOffset) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QAccessibleTextInterface16textBeforeOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_(
    const QAccessibleTextInterface *self,
    int offset,
    QAccessible::TextBoundaryType boundaryType,
    int *startOffset,
    int *endOffset) {
  return new QString(
      self->textBeforeOffset(
          offset,
          boundaryType,
          startOffset,
          endOffset));
}

//  QString QAccessibleTextInterface::textAfterOffset(int offset,
//      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
//      *endOffset) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QAccessibleTextInterface15textAfterOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_(
    const QAccessibleTextInterface *self,
    int offset,
    QAccessible::TextBoundaryType boundaryType,
    int *startOffset,
    int *endOffset) {
  return new QString(
      self->textAfterOffset(
          offset,
          boundaryType,
          startOffset,
          endOffset));
}

//  QString QAccessibleTextInterface::textAtOffset(int offset,
//      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
//      *endOffset) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QAccessibleTextInterface12textAtOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_(
    const QAccessibleTextInterface *self,
    int offset,
    QAccessible::TextBoundaryType boundaryType,
    int *startOffset,
    int *endOffset) {
  return new QString(
      self->textAtOffset(
          offset,
          boundaryType,
          startOffset,
          endOffset));
}

//  int QAccessibleTextInterface::characterCount() const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QAccessibleTextInterface14characterCountEv(
    const QAccessibleTextInterface *self) {
  return self->characterCount();
}

//  QRect QAccessibleTextInterface::characterRect(int offset) const
extern "C" Q_DECL_EXPORT
QRect *ritual_ZNK24QAccessibleTextInterface13characterRectEi(
    const QAccessibleTextInterface *self,
    int offset) {
  return new QRect(self->characterRect(offset));
}

//  int QAccessibleTextInterface::offsetAtPoint(const QPoint &point) const
extern "C" Q_DECL_EXPORT
int ritual_ZNK24QAccessibleTextInterface13offsetAtPointERK6QPoint(
    const QAccessibleTextInterface *self,
    const QPoint *point) {
  return self->offsetAtPoint(*point);
}

//  void QAccessibleTextInterface::scrollToSubstring(int startIndex, int
//      endIndex)
extern "C" Q_DECL_EXPORT
void ritual_ZN24QAccessibleTextInterface17scrollToSubstringEii(
    QAccessibleTextInterface *self,
    int startIndex,
    int endIndex) {
  self->scrollToSubstring(startIndex, endIndex);
}

//  QString QAccessibleTextInterface::attributes(int offset, int
//      *startOffset, int *endOffset) const
extern "C" Q_DECL_EXPORT
QString *ritual_ZNK24QAccessibleTextInterface10attributesEiPiS0_(
    const QAccessibleTextInterface *self,
    int offset,
    int *startOffset,
    int *endOffset) {
  return new QString(self->attributes(offset, startOffset, endOffset));
}

//  a Python function taken by a CuteQAccessibleTextInterface, for the
//      function named by the key
extern "C" Q_DECL_EXPORT
bool ritual_take_QAccessibleTextInterface(
    QAccessibleTextInterface *self,
    const char *key,
    void *call) {
  return static_cast<CuteQAccessibleTextInterface *>(self)->take(key, call);
}

#endif  // QT_CONFIG(accessibility)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(accessibility)

//  QAccessibleTextInterface::QAccessibleTextInterface()
extern "C" Q_DECL_EXPORT
QAccessibleTextInterface *ritual_ZN24QAccessibleTextInterfaceC1Ev() {
  return new CuteQAccessibleTextInterface();
}

//  QString QAccessibleTextInterface::textBeforeOffset(int offset,
//      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
//      *endOffset) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK24QAccessibleTextInterface16textBeforeOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_(
    const QAccessibleTextInterface *self,
    int offset,
    QAccessible::TextBoundaryType boundaryType,
    int *startOffset,
    int *endOffset) {
  return new QString(
      self->QAccessibleTextInterface::textBeforeOffset(
          offset,
          boundaryType,
          startOffset,
          endOffset));
}

//  QString QAccessibleTextInterface::textAfterOffset(int offset,
//      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
//      *endOffset) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK24QAccessibleTextInterface15textAfterOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_(
    const QAccessibleTextInterface *self,
    int offset,
    QAccessible::TextBoundaryType boundaryType,
    int *startOffset,
    int *endOffset) {
  return new QString(
      self->QAccessibleTextInterface::textAfterOffset(
          offset,
          boundaryType,
          startOffset,
          endOffset));
}

//  QString QAccessibleTextInterface::textAtOffset(int offset,
//      QAccessible::TextBoundaryType boundaryType, int *startOffset, int
//      *endOffset) const
extern "C" Q_DECL_EXPORT
QString *ritual_own_ZNK24QAccessibleTextInterface12textAtOffsetEiN11QAccessible16TextBoundaryTypeEPiS2_(
    const QAccessibleTextInterface *self,
    int offset,
    QAccessible::TextBoundaryType boundaryType,
    int *startOffset,
    int *endOffset) {
  return new QString(
      self->QAccessibleTextInterface::textAtOffset(
          offset,
          boundaryType,
          startOffset,
          endOffset));
}

//  the QMetaType of QAccessibleTextInterface, as QMetaType::fromType gives
//      it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QAccessibleTextInterface() {
  return new QMetaType(QMetaType::fromType<QAccessibleTextInterface>());
}

#endif  // QT_CONFIG(accessibility)
