//  Written by hand on 2026-12-16, whole, and kept by hand; see
//  bin/dev_tooling/by_hand.txt. Qt declares QQuickGradient in
//  QtQuick/private/qquickrectangle_p.h. QML makes them, as 'Gradient', and
//  the gradients of QtQuickShapes, which QAreaSeries::gradient hands out,
//  are built on it: an eldritch class. Each ritual is on a public function
//  of the class alone.
#include <QtQuick/QtQuick>
#ifndef CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtQuick/private/qquickrectangle_p.h>
#endif  // CUTIENATOR_NOT_IN_COMMON_HEADER
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qpointer.h>
#include <QtGui/qbrush.h>
#include <QtGui/qcolor.h>
#include <QtQml/qqmllist.h>
#include <utility>

//  Which gradients a program put which stop into. A stop goes with the
//  gradient it was made in, and Qt does not tell another one that has it in
//  its list: it goes on reading where the stop was. So as a stop goes, it is
//  taken out of the list of each gradient that has it, and each says that it
//  is to be drawn anew.
class CuteStopUsers : public QObject {
public:
  QMultiHash<QObject *, QPointer<QQuickGradient>> users;

  void note(QQuickGradient *gradient, QQuickGradientStop *stop) {
    QObject *held = stop;
    if (users.contains(held, QPointer<QQuickGradient>(gradient)))
      return;
    users.insert(held, QPointer<QQuickGradient>(gradient));
    connect(
        held, &QObject::destroyed, this, &CuteStopUsers::forget,
        static_cast<Qt::ConnectionType>(
            Qt::DirectConnection | Qt::UniqueConnection));
  }

  void forget(QObject *gone) {
    const QList<QPointer<QQuickGradient>> found = users.values(gone);
    users.remove(gone);
    for (const QPointer<QQuickGradient> &gradient : found) {
      if (!gradient)
        continue;
      QQmlListProperty<QQuickGradientStop> list = gradient->stops();
      QList<QQuickGradientStop *> left;
      const qsizetype count = list.count(&list);
      for (qsizetype index = 0; index < count; ++index) {
        QQuickGradientStop *stop = list.at(&list, index);
        if (static_cast<QObject *>(stop) != gone)
          left.append(stop);
      }
      if (left.size() == count)
        continue;
      list.clear(&list);
      for (QQuickGradientStop *stop : std::as_const(left))
        list.append(&list, stop);
      gradient->updated();
    }
  }

  //  Never removed: Qt may remove a stop as the program ends.
  static CuteStopUsers *all() {
    static CuteStopUsers *one = new CuteStopUsers();
    return one;
  }
};

//  QQmlListProperty<QQuickGradientStop> QQuickGradient::stops()
extern "C" Q_DECL_EXPORT
QQmlListProperty<QQuickGradientStop> *ritual_cute_quick_gradient_stops(
    QQuickGradient *self) {
  return new QQmlListProperty<QQuickGradientStop>(self->stops());
}

//  Removes a copy 'ritual_cute_quick_gradient_stops' made.
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_drop_stops(
    QQmlListProperty<QQuickGradientStop> *list) {
  delete list;
}

//  Has a stop about to be put into the list of a gradient taken out of it
//  again as the stop goes; see 'CuteStopUsers'.
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_note_stop(
    QQuickGradient *self,
    QQuickGradientStop *stop) {
  CuteStopUsers::all()->note(self, stop);
}

//  Orientation QQuickGradient::orientation() const
extern "C" Q_DECL_EXPORT
int ritual_cute_quick_gradient_orientation(const QQuickGradient *self) {
  return self->orientation();
}

//  void QQuickGradient::setOrientation(Orientation orientation)
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_set_orientation(
    QQuickGradient *self,
    int orientation) {
  self->setOrientation(
      static_cast<QQuickGradient::Orientation>(orientation));
}

//  QGradientStops QQuickGradient::gradientStops() const, laid out in two
//  lists Python made: Qt's QGradientStop is a std::pair<qreal, QColor>,
//  which no cute QList holds.
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_gradient_stops(
    const QQuickGradient *self,
    QList<qreal> *positions,
    QList<QColor> *colors) {
  const QGradientStops stops = self->gradientStops();
  positions->clear();
  colors->clear();
  for (const QGradientStop &stop : stops) {
    positions->append(stop.first);
    colors->append(stop.second);
  }
}

//  void QQuickGradient::updated()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_updated(QQuickGradient *self) {
  self->updated();
}

//  void QQuickGradient::orientationChanged()
extern "C" Q_DECL_EXPORT
void ritual_cute_quick_gradient_orientation_changed(QQuickGradient *self) {
  self->orientationChanged();
}
