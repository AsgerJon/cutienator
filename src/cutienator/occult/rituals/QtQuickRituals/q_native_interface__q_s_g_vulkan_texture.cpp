//  Written by dev_tooling.RitualGenerator from the records of
//  QtQuick/qsgtexture_platform.h, Qt 6.12.0. Edited by hand on 2026-11-27:
//  what names Vulkan's types stands under '__has_include(<vulkan/vulkan.h>)'
//  as well, as in every other ritual file naming them, since Qt's
//  'qvulkaninstance.h' stands in for those types with others of its own
//  ('quint64' for 'VkImage') when Vulkan's headers are missing, which no
//  function of Qt's library takes. Edited by hand on 2026-12-12: the
//  Cute++ class CuteQNativeInterface_QSGVulkanTexture, with
//  ritual_ZN16QNativeInterface16QSGVulkanTextureC1Ev making one and
//  ritual_take_QNativeInterface_QSGVulkanTexture handing it a Python
//  function, as RitualGenerator writes for the class of OpenGL beside it.
//  Kept as it is when the generator runs again.
#include <QtGui/qtguiglobal.h>
#include <QtQuick/qtquickglobal.h>
#if QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)
#include <QtQuick/QtQuick>
#include <QtQuick/qsgtexture_platform.h>
#include <QtCore/qsize.h>
#include <QtCore/QSize>
#include <QtCore/QFlags>
#include <QtQuick/QQuickWindow>
#include <cstring>

//  A QNativeInterface::QSGVulkanTexture that Python can take functions over
//  in, written by hand on 2026-12-12. Every
//  QNativeInterface::QSGVulkanTexture Python makes is one. Each function
//  below asks the Python function handed over for it; Qt has no function
//  of its own for either, so without one it answers VK_NULL_HANDLE and
//  VK_IMAGE_LAYOUT_UNDEFINED, as Qt's own native interface does for a
//  texture with no image. A handle of Vulkan crosses as its 64 bits, the
//  size of a non-dispatchable handle of Vulkan on every system (a pointer
//  where pointers have 64 bits, a uint64_t elsewhere), and a VkImageLayout
//  as C's 'int'.
typedef quint64 (*CuteQNativeInterface_QSGVulkanTextureCall0)(const void *, int *);
typedef int (*CuteQNativeInterface_QSGVulkanTextureCall1)(const void *, int *);
class CuteQNativeInterface_QSGVulkanTexture : public QNativeInterface::QSGVulkanTexture {
public:
  using QNativeInterface::QSGVulkanTexture::QSGVulkanTexture;
  void *taken[2] = {};

  bool take(const char *key, void *call) {
    if (!std::strcmp(key, "_ZNK16QNativeInterface16QSGVulkanTexture11nativeImageEv")) {
      taken[0] = call;
      return true;
    }
    if (!std::strcmp(key, "_ZNK16QNativeInterface16QSGVulkanTexture17nativeImageLayoutEv")) {
      taken[1] = call;
      return true;
    }
    return false;
  }

  //  VkImage QNativeInterface::QSGVulkanTexture::nativeImage() const
  VkImage nativeImage() const override {
    static_assert(sizeof(VkImage) == sizeof(quint64),
                  "a handle of Vulkan has 64 bits");
    if (taken[0]) {
      int cuteHandled = 0;
      CuteQNativeInterface_QSGVulkanTextureCall0 cuteCall = reinterpret_cast<CuteQNativeInterface_QSGVulkanTextureCall0>(taken[0]);
      quint64 cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) {
        VkImage cuteImage;
        std::memcpy(&cuteImage, &cuteGiven, sizeof(cuteImage));
        return cuteImage;
      }
    }
    return VK_NULL_HANDLE;
  }

  //  VkImageLayout QNativeInterface::QSGVulkanTexture::nativeImageLayout()
  //      const
  VkImageLayout nativeImageLayout() const override {
    if (taken[1]) {
      int cuteHandled = 0;
      CuteQNativeInterface_QSGVulkanTextureCall1 cuteCall = reinterpret_cast<CuteQNativeInterface_QSGVulkanTextureCall1>(taken[1]);
      int cuteGiven = cuteCall(this, &cuteHandled);
      if (cuteHandled) return static_cast<VkImageLayout>(cuteGiven);
    }
    return VK_IMAGE_LAYOUT_UNDEFINED;
  }
};

//  QNativeInterface::QSGVulkanTexture::QSGVulkanTexture()
//  Written by hand on 2026-12-12: the Cute++ class above fills in every
//  function Qt leaves open, so one is made, for a class of Python built on
//  QNativeInterface::QSGVulkanTexture.
extern "C" Q_DECL_EXPORT
QNativeInterface::QSGVulkanTexture *ritual_ZN16QNativeInterface16QSGVulkanTextureC1Ev() {
  return new CuteQNativeInterface_QSGVulkanTexture();
}

//  a Python function taken by a CuteQNativeInterface_QSGVulkanTexture, for
//      the function named by the key
//  Written by hand on 2026-12-12.
extern "C" Q_DECL_EXPORT
bool ritual_take_QNativeInterface_QSGVulkanTexture(
    QNativeInterface::QSGVulkanTexture *self,
    const char *key,
    void *call) {
  return static_cast<CuteQNativeInterface_QSGVulkanTexture *>(self)->take(key, call);
}

//  QNativeInterface::QSGVulkanTexture::~QSGVulkanTexture()
extern "C" Q_DECL_EXPORT
void ritual_ZN16QNativeInterface16QSGVulkanTextureD1Ev(
    QNativeInterface::QSGVulkanTexture *self) {
  delete self;
}

//  VkImage QNativeInterface::QSGVulkanTexture::nativeImage() const
extern "C" Q_DECL_EXPORT
VkImage *ritual_ZNK16QNativeInterface16QSGVulkanTexture11nativeImageEv(
    const QNativeInterface::QSGVulkanTexture *self) {
  return new VkImage(self->nativeImage());
}

//  VkImageLayout QNativeInterface::QSGVulkanTexture::nativeImageLayout()
//      const
extern "C" Q_DECL_EXPORT
VkImageLayout *ritual_ZNK16QNativeInterface16QSGVulkanTexture17nativeImageLayoutEv(
    const QNativeInterface::QSGVulkanTexture *self) {
  return new VkImageLayout(self->nativeImageLayout());
}

//  QSGTexture *QNativeInterface::QSGVulkanTexture::fromNative(VkImage image,
//      VkImageLayout layout, QQuickWindow *window, const QSize &size,
//      QQuickWindow::CreateTextureOptions options)
extern "C" Q_DECL_EXPORT
QSGTexture *ritual_ZN16QNativeInterface16QSGVulkanTexture10fromNativeEP9VkImage_T13VkImageLayoutP12QQuickWindowRK5QSize6QFlagsINS4_19CreateTextureOptionEE(
    VkImage image,
    const VkImageLayout *layout,
    QQuickWindow *window,
    const QSize *size,
    int options) {
  return QNativeInterface::QSGVulkanTexture::fromNative(
      image,
      *layout,
      window,
      *size,
      QFlags<QQuickWindow::CreateTextureOption>::fromInt(options));
}

//  a VkImage a ritual of QNativeInterface::QSGVulkanTexture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QNativeInterface_QSGVulkanTexture__VkImage(VkImage *self) {
  delete self;
}

//  a VkImageLayout a ritual of QNativeInterface::QSGVulkanTexture gave
extern "C" Q_DECL_EXPORT
void ritual_drop_QNativeInterface_QSGVulkanTexture__VkImageLayout(
    VkImageLayout *self) {
  delete self;
}

#endif  // QT_CONFIG(vulkan) && __has_include(<vulkan/vulkan.h>)

//  Added by dev_tooling.RitualGenerator on 2026-12-02: the rituals
//  running only Qt's own function of what Python takes over, and the
//  constructors of a class whose abstract methods Python now writes.

#include <QtCore/qmetatype.h>

#if QT_CONFIG(vulkan) || defined(Q_QDOC)

//  the QMetaType of QNativeInterface::QSGVulkanTexture, as
//      QMetaType::fromType gives it
extern "C" Q_DECL_EXPORT
QMetaType *ritual_meta_type_QNativeInterface_QSGVulkanTexture() {
  return new QMetaType(QMetaType::fromType<QNativeInterface::QSGVulkanTexture>());
}

#endif  // QT_CONFIG(vulkan) || defined(Q_QDOC)
