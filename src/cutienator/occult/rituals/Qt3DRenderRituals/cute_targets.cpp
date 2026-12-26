//  Written by hand on 2026-12-24, whole, and kept by hand (the ledger's
//  P277): a QRenderTarget that nothing can be drawn into. Qt's renderer lets
//  go of a batch of changes with each frame it cannot draw so, has 64 of
//  them, and ended the program with the one after.
//
//  - A target with no output has one nobody is told of.
//  - An output with no texture, or with one of no size or of another scene,
//    draws into a texture of one pixel nobody is told of, until it has a
//    better one: a program that gives a texture the size of its window has
//    it at nothing for a while.
//  - The output holds a texture that is outside of its scene.
#include <QtCore/qhash.h>
#include <QtCore/qlist.h>
#include <QtCore/qobject.h>
#include <QtCore/qpointer.h>
#include <QtCore/qset.h>
#include <Qt3DCore/qnode.h>
#include <Qt3DCore/private/qnode_p.h>
#include <Qt3DRender/qabstracttexture.h>
#include <Qt3DRender/qrendertarget.h>
#include <Qt3DRender/qrendertargetoutput.h>
#include <Qt3DRender/qtexture.h>
#include <utility>

namespace {

using Qt3DCore::QNode;
using Qt3DCore::QNodePrivate;
using Qt3DRender::QAbstractTexture;
using Qt3DRender::QRenderTarget;
using Qt3DRender::QRenderTargetOutput;

const QNode *topOf(const QNode *node) {
  while (node->parentNode()) node = node->parentNode();
  return node;
}

class CuteNoTexture final : public Qt3DRender::QTexture2D {
public:
  explicit CuteNoTexture(QNode *parent) : Qt3DRender::QTexture2D(parent) {
    setFormat(QAbstractTexture::RGBA8_UNorm);
    setSize(1, 1);
  }
};

class CuteNoOutput final : public QRenderTargetOutput {
public:
  explicit CuteNoOutput(QNode *parent) : QRenderTargetOutput(parent) {
    setAttachmentPoint(QRenderTargetOutput::Color0);
    setTexture(new CuteNoTexture(this));
  }
};

//  What a program gave an output, and what the output has for now.
class CuteOutput final : public QObject {
public:
  explicit CuteOutput(QRenderTargetOutput *output)
      : m_output(output), m_wanted(output->texture()) {
    connect(output, &QRenderTargetOutput::textureChanged, this,
            [this] {
              //  What it has, whatever a program says as it emits the signal
              //  itself: what is given below, or one of the program's, which
              //  may hear of a change below and make another.
              QAbstractTexture *texture = m_output->texture();
              if (texture && texture == m_given) return;
              m_wanted = texture;
              look();
            });
    look();
  }

  QAbstractTexture *wanted() const { return m_wanted; }

private:
  void look() {
    m_isToLook = true;
    if (m_isLooking) return;
    m_isLooking = true;
    while (std::exchange(m_isToLook, false)) lookOnce();
    m_isLooking = false;
  }

  void lookOnce() {
    for (const auto &link : std::as_const(m_links)) disconnect(link);
    m_links.clear();
    const QPointer<QAbstractTexture> texture = m_wanted;
    bool isFit = texture && texture->width() > 0 && texture->height() > 0;
    if (texture) {
      const auto *here = QNodePrivate::get(m_output)->m_scene;
      const auto *there = QNodePrivate::get(texture)->m_scene;
      if (here && there && here != there) isFit = false;
      else if (here && (!there || topOf(texture) != topOf(m_output)))
        texture->setParent(m_output);
      const auto again = [this] { look(); };
      m_links.append(connect(
          texture, &QAbstractTexture::widthChanged, this, again));
      m_links.append(connect(
          texture, &QAbstractTexture::heightChanged, this, again));
      hearUp(texture);
    }
    hearUp(m_output);
    if (m_isToLook) return;
    if (!isFit && !m_none) m_none = new CuteNoTexture(m_output);
    m_given = isFit ? texture.data() : m_none.data();
    if (m_output->texture() != m_given) {
      //  A program that heard of changes was handed the texture of none. By
      //  hand on 2026-12-26 (the ledger's P333).
      const QSignalBlocker quiet(m_output);
      m_output->setTexture(m_given);
      QNodePrivate::get(m_output)->update();
    }
    if (isFit && !m_isToLook) delete m_none.data();
  }

  void hearUp(QNode *node) {
    for (; node; node = node->parentNode())
      m_links.append(connect(
          node, &QNode::parentChanged, this, [this] { look(); }));
  }

  QRenderTargetOutput *const m_output;
  QPointer<QAbstractTexture> m_wanted;
  QPointer<CuteNoTexture> m_none;
  QPointer<QAbstractTexture> m_given;
  QList<QMetaObject::Connection> m_links;
  bool m_isLooking = false;
  bool m_isToLook = false;
};

//  Has a target with no output draw into one nobody is told of.
class CuteTarget final : public QObject {
public:
  explicit CuteTarget(QRenderTarget *target) : m_target(target) {}

  void look() {
    CuteNoOutput *none = nullptr;
    bool hasOther = false;
    for (QRenderTargetOutput *output : m_target->outputs()) {
      if (auto *own = dynamic_cast<CuteNoOutput *>(output)) {
        none = own;
        continue;
      }
      hasOther = true;
      if (m_heard.contains(output)) continue;
      m_heard.insert(output);
      //  Behind what Qt does itself, which takes it off the list.
      connect(output, &QNode::nodeDestroyed, this, [this, output] {
        m_heard.remove(output);
        look();
      });
    }
    if (hasOther && none) delete none;
    if (!hasOther && !none)
      m_target->addOutput(new CuteNoOutput(m_target));
  }

private:
  QRenderTarget *const m_target;
  QSet<const QRenderTargetOutput *> m_heard;
};

//  Never removed itself: a node may go after everything of this file has.
struct CuteKnown {
  QHash<const QRenderTargetOutput *, CuteOutput *> outputs;
  QHash<const QRenderTarget *, CuteTarget *> targets;
};

CuteKnown &known() {
  static CuteKnown *one = new CuteKnown;
  return *one;
}

}  // namespace

//  Called with an output as Python makes or meets it.
extern "C" Q_DECL_EXPORT
void ritual_cute_output_used(QRenderTargetOutput *output) {
  if (known().outputs.contains(output)) return;
  known().outputs.insert(output, new CuteOutput(output));
  QObject::connect(output, &QNode::nodeDestroyed,
                   [output] { delete known().outputs.take(output); });
}

//  The texture a program gave an output.
extern "C" Q_DECL_EXPORT
QAbstractTexture *ritual_cute_texture_told(QRenderTargetOutput *output) {
  const auto *one = known().outputs.value(output);
  return one ? one->wanted() : output->texture();
}

//  Called with a target as Python makes or meets it, and as it gets or loses
//  an output.
extern "C" Q_DECL_EXPORT
void ritual_cute_target_used(QRenderTarget *target) {
  auto *one = known().targets.value(target);
  if (!one) {
    one = new CuteTarget(target);
    known().targets.insert(target, one);
    QObject::connect(target, &QNode::nodeDestroyed,
                     [target] { delete known().targets.take(target); });
  }
  one->look();
}

//  The outputs a program gave a target.
extern "C" Q_DECL_EXPORT
QList<QRenderTargetOutput *> *ritual_cute_outputs_told(
    const QRenderTarget *target) {
  auto *told = new QList<QRenderTargetOutput *>;
  for (QRenderTargetOutput *output : target->outputs())
    if (!dynamic_cast<CuteNoOutput *>(output)) told->append(output);
  return told;
}
